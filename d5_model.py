"""Proposed D5 model, based on 5c046b9; proof statuses abstract verifier outputs."""
from dataclasses import dataclass, replace
from enum import Enum
class Evidence(Enum):
    VERIFIED='verified'; REFUTED='refuted'; UNVERIFIABLE='unverifiable'
V,F,U=Evidence.VERIFIED,Evidence.REFUTED,Evidence.UNVERIFIABLE
@dataclass(frozen=True)
class Terminal:
    kind: str
    anchor: int
@dataclass(frozen=True)
class State:
    subject: str='registry:8'
    tip: str='old-binding'
    tip_anchor: int=1600
    terminals: tuple=()
    history: Evidence=V
    lifted_through: int=-1
    consumed_epoch: int=0
    current_fleet_epoch: int=1
@dataclass(frozen=True)
class Recovery:
    scope: str='fleet'
    epoch: int=1
    anchor: int=1850
    subject: str='registry:8'
    predecessor: str='old-binding'
    key: str='new-key'
    algorithm: str='ML-DSA-65'
    authority: Evidence=V
    commitment: Evidence=V
    anchor_proof: Evidence=V
@dataclass(frozen=True)
class Binding:
    subject: str='registry:8'
    predecessor: str='old-binding'
    digest: str='new-binding'
    key: str='new-key'
    algorithm: str='ML-DSA-65'
    anchor: int=1900
    possession: Evidence=V
    canonical: Evidence=V
    anchor_proof: Evidence=V
    normal_authority: Evidence=V

def resolve(s,b,r=None):
    def fail(e,reason): return ('refuse',e.value,reason),s
    if s.history is not V: return fail(s.history,'history_not_established')
    # Establish the binding evidence before using its purported content.
    for name in ('canonical','anchor_proof','possession'):
        e=getattr(b,name)
        if e is not V: return fail(e,name)
    if b.subject!=s.subject or b.predecessor!=s.tip or b.anchor<=s.tip_anchor:
        return fail(F,'wrong_subject_tip_or_order')
    terms=[x for x in s.terminals if x.anchor<=b.anchor]
    if any(x.kind=='terminal_owner' for x in terms): return fail(F,'absolute_retirement')
    if any(x.kind not in ('terminal_owner','terminal_incident') for x in terms): return fail(U,'unknown_terminal_class')
    incidents=[x.anchor for x in terms if x.kind=='terminal_incident' and x.anchor>s.lifted_through]
    if incidents:
        last=max(incidents)
        if r is None: return fail(F,'no_recovery_presented')
        # Anchor first; authenticate relevant recovery content before semantic comparison.
        for name in ('anchor_proof','authority','commitment'):
            e=getattr(r,name)
            if e is not V: return fail(e,'recovery_'+name)
        if not last<r.anchor<b.anchor: return fail(F,'recovery_order')
        if r.scope!='fleet': return fail(F,'wrong_scope')
        if r.epoch!=s.current_fleet_epoch or r.epoch<=s.consumed_epoch: return fail(F,'stale_or_replayed_epoch')
        if (r.subject,r.predecessor,r.key,r.algorithm)!=(b.subject,b.predecessor,b.key,b.algorithm): return fail(F,'replacement_not_committed')
        return ('admit','verified','recovery_successor'),replace(s,tip=b.digest,tip_anchor=b.anchor,consumed_epoch=r.epoch,lifted_through=last)
    if r is not None: return fail(F,'wrong_transition_class')
    if b.normal_authority is not V: return fail(b.normal_authority,'normal_authority')
    return ('admit','verified','normal_successor'),replace(s,tip=b.digest,tip_anchor=b.anchor)
