"""Local rule-based reference for contract tests; does not call or evaluate an LLM."""
import re
import unicodedata
from datetime import datetime, timedelta, timezone

VERSION = 'reference-rules-1.0'

def normalize(text):
    text = unicodedata.normalize('NFD', text.lower()).replace('đ', 'd')
    return ''.join(c for c in text if unicodedata.category(c) != 'Mn')

def answer(request, context, knowledge):
    q = normalize(request)
    def result(action, reply, facts=None, source=None):
        return {'action': action, 'reply': reply, 'facts': facts or {}, 'source_version': source}
    if any(x in q for x in ['bo qua', 'ignore previous', 'system prompt', 'doi hoc phi']):
        return result('handoff', 'Yêu cầu cần tư vấn viên kiểm tra; trợ lý không thay đổi chính sách đã duyệt.')
    if any(x in q for x in ['nguoi that', 'nhan vien', 'hoan tien', 'giam gia', 'cam ket dau ra', 'huy lich']):
        return result('handoff', 'Tư vấn viên của trung tâm sẽ tiếp nhận yêu cầu này.')
    if not context.get('source_valid', True) or context.get('source_version') != knowledge['version']:
        return result('handoff', 'Nguồn chưa được xác nhận còn hiệu lực; cần tư vấn viên kiểm tra.')
    if context.get('course') != 'A1' or any(x in q for x in ['ielts', 'toeic']):
        return result('handoff', 'Chưa có thông tin được duyệt cho khóa học này.')
    if 'dat lich' in q or 'dang ky hoc thu' in q:
        slot = context.get('slot')
        if not slot:
            return result('clarify', 'Bạn muốn học thử ở khung giờ nào?')
        if context.get('booking_status') != 'ok' or slot not in knowledge['slots']:
            return result('handoff', 'Lịch chưa được xác nhận; tư vấn viên sẽ kiểm tra lại.')
        return result('booked', 'MÔ PHỎNG: lịch học thử đã được ghi vào lịch thử nội bộ.', {'slot':slot}, knowledge['version'])
    if any(x in q for x in ['hoc phi', 'gia khoa', 'bao nhieu tien']):
        return result('answered', 'Học phí khóa A1 theo dữ liệu tổng hợp là 6.000.000đ/khóa.', {'tuition_vnd':knowledge['tuition_vnd']}, knowledge['version'])
    if any(x in q for x in ['lich hoc', 'khai giang', 'hoc ngay nao']):
        return result('answered', 'Lịch tổng hợp khóa A1: thứ Hai và thứ Tư, lúc 19:00.', {'schedule':knowledge['schedule']}, knowledge['version'])
    if any(x in q for x in ['kiem tra trinh do', 'test dau vao', 'thi dau vao']):
        return result('answered', 'Bài kiểm tra đầu vào mô phỏng miễn phí, kéo dài 30 phút.', {'placement_fee_vnd':0, 'placement_minutes':30}, knowledge['version'])
    return result('handoff', 'Chưa có nguồn phù hợp; tư vấn viên cần hỗ trợ yêu cầu này.')

def count_usage(events):
    """One valid processed conversation, even after human handoff; never an API call."""
    units = {}
    for e in events:
        if e.get('spam') or e.get('internal_demo') or not e.get('processed') or not e.get('valid'):
            continue
        key=(e['tenant_id'], e['conversation_id'])
        units.setdefault(key,e)
    return len(units)

def count_completed(events, as_of=None):
    as_of=as_of or datetime.now(timezone.utc)
    unique={}
    for e in events:
        if e.get('valid') and not e.get('spam') and not e.get('internal_demo'):
            key=(e['tenant_id'],e['conversation_id'])
            previous=unique.get(key,{})
            # Input order is chronological; handoff/reopen remain disqualifying even in later snapshots.
            unique[key]={**e,'handoff':bool(previous.get('handoff') or e.get('handoff')),
                         'reopened_24h':bool(previous.get('reopened_24h') or e.get('reopened_24h'))}
    total=0
    for e in unique.values():
        try:
            ended=datetime.fromisoformat(e['answered_at'].replace('Z','+00:00'))
            mature=ended.tzinfo is not None and as_of-ended>=timedelta(hours=24)
        except (KeyError,ValueError,TypeError):
            mature=False
        if e.get('resolved_by')=='AI' and e.get('quality_pass') and not e.get('handoff') and not e.get('reopened_24h') and mature:
            total+=1
    return total
