"""Replay explicit JSON vectors. Python 3.10+; standard library only."""
import json, sys
from dataclasses import asdict, replace
from pathlib import Path
from d5_model import State, Terminal, Recovery, Binding, Evidence, resolve

def encode(x):
    if isinstance(x, Evidence): return x.value
    if isinstance(x, dict): return {k:encode(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)): return [encode(v) for v in x]
    return x

def parse(cls,x):
    x=dict(x)
    for key in ('history','authority','commitment','anchor_proof','possession','canonical','normal_authority'):
        if key in x: x[key]=Evidence(x[key])
    if 'terminals' in x: x['terminals']=tuple(Terminal(**t) for t in x['terminals'])
    return cls(**x)

def test_step(s,step):
    if 'append_terminal' in step:
        s=replace(s,terminals=s.terminals+(Terminal(**step['append_terminal']),))
    b=parse(Binding,step['bind']); r=parse(Recovery,step['recovery']) if step['recovery'] is not None else None
    (decision,evidence,reason),out=resolve(s,b,r)
    expected=dict(encode(asdict(s)),**step['expected_state_patch'])
    assert ('bind_admit' if decision=='admit' else 'bind_reject')==step['expected_verdict'], (decision,reason)
    assert evidence==step['expected_evidence'], (evidence,reason)
    assert encode(asdict(out))==expected, ('post_state_mismatch',encode(asdict(out)),expected)
    if decision=='refuse': assert out==s
    return out,reason

def run(path):
    data=json.loads(Path(path).read_text()); cases=data['cases']; ids=set(); steps=0
    for c in cases:
        assert c['case_id'] not in ids; ids.add(c['case_id'])
        s=parse(State,c['state']); seq=c['steps'] if c['mode']=='d5_sequence' else [c]
        try:
            for st in seq: s,reason=test_step(s,st); steps+=1
            assert (seq[-1]['expected_verdict'],seq[-1]['expected_evidence'])==(c['expected_verdict'],c['expected_evidence'])
        except AssertionError as e: raise AssertionError(c['case_id'],e) from e
        print(f"PASS {c['case_id']}: {c['expected_verdict']}/{c['expected_evidence']} ({reason})")
    print(f'{len(cases)}/{len(cases)} cases passed ({steps} transition evaluations)')
if __name__=='__main__': run(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('recovery-classes-vectors.d5.json'))
