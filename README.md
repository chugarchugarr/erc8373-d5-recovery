# ERC-8373 D5 — proposed recovery-authority model and vectors

Research contribution for independent replay, November 27, 2026. Submitted by chugarchugarr for discussion; not an adopted specification or a patch to the reference consumer.

## Reproduce

Requires Python 3.10+ and no external libraries. From this directory:

```sh
python3 replay.py
```

Expected: `32/32 cases passed (35 transition evaluations)`. 29 single-step cases and three two-step cases. The extra three evaluations are the successful recovery setup steps. Every step checks decision, evidence and complete resulting state, including unchanged state on refusal. `test-results.txt` is the local replay output. `generate_vectors.py` reconstructs the 32 vectors from the previously posted model's test definitions; it does not call the model to generate expected outcomes. The original artifact was not mounted; the model and cases were reconstructed from the recorded source in the prior discussion, not claimed byte-identical to the former archive.

## Compare to the current 20 cases

Baseline: https://github.com/TMerlini/ERCs/blob/3261ffa1d1492c5356e6a4eb703358ec2bae0500/assets/erc-8373/recovery-classes-vectors.json

Git blob: `062893a3bb69bf081bea2f609cae87c1e04a59c5` (verified from the GitHub file metadata). The proposal preserves the upstream envelope `description`, `cases`, `case_id`, `mode`, `expected_verdict`, and uses `bind_admit` / `bind_reject`. The new `d5_transition` and `d5_sequence` modes add explicit pre-state, proof-status inputs, recovery data, evidence verdict and expected state changes. Existing upstream `classify` / `bind_gate` modes are unchanged. This is a shape-aligned extension, NOT drop-in input to `recovery_check.py`. `related_upstream_case_ids` identifies conceptual overlap, not equivalent input or full coverage. Empty crosswalks do not establish novelty.

Download the original pinned JSON separately, preserving its exact bytes. Then:

```sh
python3 compare_upstream.py /path/to/recovery-classes-vectors.json
```

The comparison verifies the upstream Git blob SHA, 20 unique case IDs, absence of collisions with proposal IDs and validity of crosswalk references. It does not run the upstream checker or claim semantic equivalence. The upstream file was inspected through GitHub; direct download was unavailable in the local environment, so this optional byte-level comparison was not executed here.

## Proposed D5 semantics

- Identity-wide terminality, inclusive at its authenticated timestamp. `terminal_owner` is absolute. `terminal_incident` requires an independently authorized `seed_epoch_rotation` declaring fleet scope.
- For the proposed timestamp-only profile, incident anchor < recovery anchor < replacement anchor. Same-time recovery is refused; no unproven ordering. A subsequent incident reimposes the restriction.
- Recovery binds subject, current predecessor, algorithm, exact replacement key, and current unused fleet epoch. Only this recovery class substitutes for normal predecessor continuity; binding anchoring, canonical form and possession remain required.
- Lift and admission are atomic in this abstract state model. Historical terminal evidence stays in the state. Refuted/unverifiable evidence refuses admission without mutation. Ordinary rotation after successful recovery uses the new tip.

## Limits and independent replay

The model assumes authenticated terminal history, independently designated recovery authority, already verified proof results, time-resolved fleet epoch, and canonical statements. Fixture labels such as `registry:8` and `new-key` are abstract identifiers, not encoded on-chain values. Evidence fields are verifier outputs, not trusted caller flags. No actual cryptography, D4 canonicalization, carrier anchoring, Solidity consumer, terminal-record admission, fleet-registration procedure, or complete D1 activation logic is executed. The original 32 cases are preserved; the suite is not exhaustive. In particular, case 05 uses incident termination with no recovery at the same timestamp; case 03 covers absolute retirement at an earlier timestamp. The strict anchor ordering, exact-current epoch, predecessor binding and atomic lift remain proposed policy choices. No normative changes or upstream integration are claimed. Independent replay and then reference-consumer tests must precede adoption.

Source discussion: https://ethereum-magicians.org/t/erc-8373-post-quantum-anchored-key-binding/29225/32
PR: https://github.com/ethereum/ERCs/pull/1932
