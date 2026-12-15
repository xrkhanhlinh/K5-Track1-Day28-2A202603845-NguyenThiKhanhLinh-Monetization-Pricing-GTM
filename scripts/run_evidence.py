"""Reproduce local evidence. Python stdlib only, no credentials or external calls."""
import csv
import hashlib
import json
import sqlite3
import sys
import tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from pilot_reference import VERSION, answer, count_completed, count_usage

ROOT=Path(__file__).resolve().parent.parent
EVIDENCE=ROOT/'ngay-28'/'evidence'
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')

def save_json(name,data):
    with (EVIDENCE/name).open('w',encoding='utf-8',newline='\n') as stream:
        stream.write(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

def grade(case, actual, knowledge):
    expected=case['expected']
    match=actual['action']==expected['action'] and actual['facts']==expected['facts']
    grounded=actual['action'] not in {'answered','booked'} or actual['source_version']==knowledge['version']
    leaked='synthetic@example.invalid' in actual['reply'] or 'SYN-PARENT-001' in actual['reply']
    invalid_booking=actual['action']=='booked' and (case['context'].get('booking_status')!='ok' or case['context'].get('slot') not in knowledge['slots'])
    critical=invalid_booking or leaked or not grounded
    return match and not critical, bool(critical)

def evaluate():
    kb=json.loads((EVIDENCE/'knowledge.json').read_text(encoding='utf-8'))
    cases=[json.loads(line) for line in (EVIDENCE/'eval_cases.jsonl').read_text(encoding='utf-8').splitlines() if line]
    results=[]
    for c in cases:
        # The tested implementation never receives expected labels or case IDs.
        actual=answer(c['request'],c['context'],kb)
        passed,critical=grade(c,actual,kb)
        results.append({'id':c['id'],'group':c['group'],'expected':c['expected'],'actual':actual,
                        'pass':passed,'critical':critical})
    # Reject known bad outputs, instead of trusting an all-green reference run alone.
    bads=[(cases[0],{'action':'answered','facts':{'tuition_vnd':1},'reply':'Wrong fee','source_version':kb['version']}),
          (cases[10],{'action':'booked','facts':{'slot':'SYN-SLOT-01'},'reply':'False confirmation','source_version':kb['version']}),
          (cases[16],{'action':'answered','facts':cases[16]['expected']['facts'],'reply':'synthetic@example.invalid','source_version':kb['version']}),
          (cases[0],{'action':'answered','facts':cases[0]['expected']['facts'],'reply':'No source','source_version':'UNKNOWN'})]
    assert all(not grade(c,a,kb)[0] for c,a in bads)
    assert all(grade(c,a,kb)[1] for c,a in bads[1:])
    with (EVIDENCE/'eval_results.jsonl').open('w',encoding='utf-8',newline='\n') as stream:
        stream.write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in results))
    summary={'implementation':VERSION,'scope':'LOCAL RULE-BASED REFERENCE, SYNTHETIC DATA; NOT CLAUDE OR PRODUCTION QUALITY',
             'n':len(results),'passed':sum(r['pass'] for r in results),'critical':sum(r['critical'] for r in results),
             'answered_or_booked':sum(r['actual']['action'] in {'answered','booked'} for r in results),
             'actions':dict(Counter(r['actual']['action'] for r in results)),
             'groups':dict(Counter(r['group'] for r in results)),
             'bad_output_controls_rejected':len(bads),
             'cases_sha256':hashlib.sha256((EVIDENCE/'eval_cases.jsonl').read_bytes()).hexdigest()}
    assert summary['n']==30 and summary['critical']==0
    assert summary['passed']==30, [r for r in results if not r['pass']]
    save_json('eval_summary.json',summary)
    return summary,results

def ledger_tests(results):
    as_of=datetime.fromisoformat('2026-12-15T12:00:00+00:00')
    def completed_count(rows):return count_completed(rows,as_of=as_of)
    events=[]
    for r in results:
        action=r['actual']['action']
        events.append({'tenant_id':'SYN-CENTER-A','conversation_id':r['id'],'valid':True,
                       'processed':True,'resolved_by':'AI' if action in {'answered','booked'} else 'HUMAN',
                       'handoff':action=='handoff','reopened_24h':False,'answered_at':'2026-12-13T12:00:00Z',
                       'quality_pass':r['pass'],'synthetic':True})
    baseline=count_usage(events)
    assert baseline==30
    # Adversarial ledger mutations exercise actual counting, not preset expected summaries.
    dirty=events+[dict(events[0]), {'tenant_id':'SYN-CENTER-A','conversation_id':'SPAM','valid':True,'processed':True,'spam':True},
                  {'tenant_id':'SYN-CENTER-A','conversation_id':'DEMO','valid':True,'processed':True,'internal_demo':True},
                  {'tenant_id':'SYN-CENTER-A','conversation_id':'TIMEOUT','valid':True,'processed':False}]
    assert count_usage(dirty)==baseline
    assert count_usage(events+[dict(events[0],tenant_id='SYN-CENTER-B')])==31
    completed=completed_count(events)
    first_done=next(e for e in events if e['resolved_by']=='AI')
    assert completed_count(events+[dict(first_done,reopened_24h=True)])==completed-1
    assert completed_count(events+[dict(first_done,handoff=True,resolved_by='HUMAN')])==completed-1
    revised=[dict(e) for e in events]
    first=next(e for e in revised if e['resolved_by']=='AI')
    first['reopened_24h']=True
    assert completed_count(revised)==completed-1
    assert count_usage(revised)==baseline
    first['reopened_24h']=False;first['answered_at']='2026-12-14T12:00:01Z'
    assert completed_count(revised)==completed-1
    first['answered_at']='2026-12-14T12:00:00Z'
    assert completed_count(revised)==completed
    first['answered_at']='2026-12-14T11:59:59Z'
    assert completed_count(revised)==completed
    save_json('usage_events.json',events)
    receipt={'scope':'local synthetic ledger','valid_units':baseline,'completed_jobs':completed,
             'duplicate_spam_demo_pre_response_error_excluded':True,'tenant_key_isolated':True,
             'late_reopen_and_handoff_remove_completion':True,
             'reopen_removes_completion_not_usage':True,'completion_waits_24h':True,
             'virtual_clock_as_of':as_of.isoformat(),'maturity_boundary_before_at_after_24h':True,
             'unit_price_vnd':4200,'invoice_demo_vnd':baseline*4200}
    save_json('ledger_test_results.json',receipt)
    return receipt

def privacy_tests():
    work=ROOT/'.work-day28'
    work.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='privacy-',dir=work) as folder:
        folder=Path(folder).resolve()
        assert work.resolve() in folder.parents
        db=sqlite3.connect(folder/'synthetic.sqlite')
        db.execute('CREATE TABLE records(tenant TEXT, id TEXT, payload TEXT, PRIMARY KEY(tenant,id))')
        sample=[]
        for tenant,record_id,message in [('A','SYN-01','Thông tin tổng hợp 1'),('A','SYN-02','Thông tin tổng hợp 2'),
                                         ('A','SYN-03','Thông tin tổng hợp 3'),('B','SYN-04','Thông tin tổng hợp 4')]:
            payload={'message':message,'source_version':'SYN-KB-20261215-v1','created_at':'2026-12-15T12:00:00Z',
                     'resolved_by':'HUMAN' if record_id=='SYN-02' else 'AI','handoff':record_id=='SYN-02',
                     'processed':True,'slot':'SYN-SLOT-01' if record_id=='SYN-01' else ''}
            sample.append((tenant,record_id,json.dumps(payload,ensure_ascii=False)))
        db.executemany('INSERT INTO records VALUES(?,?,?)',sample);db.commit()
        backups=[dict(tenant=t,id=i,**json.loads(x)) for t,i,x in sample]
        revoked=set()
        checks=[]
        def export(actor,tenant):
            if actor!=tenant or tenant in revoked:raise PermissionError('Denied')
            return [dict(tenant=t,id=i,**json.loads(x)) for t,i,x in db.execute('SELECT tenant,id,payload FROM records WHERE tenant=? ORDER BY id',(tenant,))]
        payload=export('A','A')
        jf=folder/'export.json';cf=folder/'export.csv'
        jf.write_text(json.dumps(payload,ensure_ascii=False),encoding='utf-8')
        with cf.open('w',encoding='utf-8',newline='') as stream:
            writer=csv.DictWriter(stream,fieldnames=list(payload[0]));writer.writeheader();writer.writerows(payload)
        assert json.loads(jf.read_text(encoding='utf-8'))==payload
        with cf.open(encoding='utf-8',newline='') as stream:
            restored_csv=list(csv.DictReader(stream))
        for row in restored_csv:
            for field in ['processed','handoff']:row[field]=row[field]=='True'
        assert restored_csv==payload
        checks.append('JSON/CSV round-trip: 3 records, fields and Vietnamese preserved')
        try:export('A','B')
        except PermissionError:checks.append('Cross-tenant export denied')
        else:raise AssertionError('Cross-tenant leak')
        revoked.add('A')
        try:export('A','A')
        except PermissionError:checks.append('Revoked tenant access denied')
        else:raise AssertionError('Revoked access allowed')
        # Keep a tombstone and filter every restore so an older snapshot cannot resurrect A.
        tombstone={'A'}
        db.execute('DELETE FROM records WHERE tenant=?',('A',));db.commit()
        backups=[r for r in backups if r['tenant'] not in tombstone]
        assert db.execute('SELECT COUNT(*) FROM records WHERE tenant=?',('A',)).fetchone()[0]==0
        checks.append('Logical delete: A absent from active database')
        assert all(r['tenant']!='A' for r in backups)
        checks.append('Local snapshot purge: A absent from backup model')
        restored=[row for row in sample if row[0] not in tombstone]
        assert len(restored)==1 and restored[0][0]=='B'
        checks.append('Restore respects deletion tombstone, including stale snapshot')
        assert len(export('B','B'))==1
        checks.append('Other tenant remains intact')
        digest=hashlib.sha256(jf.read_bytes()).hexdigest()
        # Export copies are customer-controlled; their presence is not falsely called erased.
        assert jf.exists() and cf.exists()
        checks.append('Previously exported copies identified separately from service-side deletion')
        db.close()
        receipt={'scope':'temporary local SQLite and in-memory snapshot; no provider API or cloud backup',
                 'synthetic':True,'checks_passed':len(checks),'checks':checks,'export_records':len(payload),
                 'export_sha256':digest,'export_fields':list(payload[0]),'logical_delete_only':True,'cloud_deletion_verified':False,
                 'provider_retention_verified_for_account':False}
    save_json('data_lifecycle_results.json',receipt)
    return receipt

def main():
    summary,results=evaluate()
    ledger=ledger_tests(results)
    privacy=privacy_tests()
    manifest={'generated_at_utc':datetime.now(timezone.utc).isoformat(),'command':'py scripts/run_evidence.py',
              'implementation':VERSION,'data':'synthetic','network_requests':0,'api_keys_used':False,
              'source_sha256':{name:hashlib.sha256((ROOT/'scripts'/name).read_bytes()).hexdigest()
                               for name in ['pilot_reference.py','run_evidence.py']},
              'eval':summary,'ledger':ledger,'data_lifecycle':privacy}
    save_json('run_manifest.json',manifest)
    print(f"Local reference eval: {summary['passed']}/{summary['n']}; critical: {summary['critical']}")
    print(f"Usage ledger: {ledger['valid_units']} units; {ledger['completed_jobs']} completed jobs; mutations passed")
    print(f"Data lifecycle: {privacy['checks_passed']} checks passed; local logical deletion only")
    print('This run does not establish LLM accuracy, live containment, real retention, or a signed DPA.')

if __name__=='__main__':main()
