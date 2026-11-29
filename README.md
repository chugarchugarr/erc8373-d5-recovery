# ERC-8373 D5: evidence-precedence successor candidate

Prepared November 28, 2026, as a successor to chugarchugarr/erc8373-d5-recovery at `5c046b9`. Published for independent replay; not adopted. Source: https://github.com/chugarchugarr/erc8373-d5-recovery/tree/5c046b9 . Merlini's posts #34–35: https://ethereum-magicians.org/t/erc-8373-post-quantum-anchored-key-binding/29225/35 . P1/P2 reconstructed from the notification text, not directly imported from the inaccessible gist.

## Reproduction

Python 3.10+, standard library only. Run `python generate_vectors.py`, then `python replay.py`. The generator reconstructs the original 32-case JSON and verifies its exact Git blob hash (`9a5f1e3a1a518aa59d1265038f9deecdb3a28c0c`), then appends 14 explicitly authored scenarios. Original case objects are unchanged. Results: 46/46 cases, 49 transition evaluations. See test-results.txt. Full state is compared at every step, including no mutation on refusal.

## Correction

Authenticate the binding before comparing its subject, predecessor or anchor time. In the incident path authenticate the recovery anchor, authority and commitment before comparing claimed order, scope, epoch or successor fields. A failed proof and unavailable proof retain their distinct evidence classifications. An already established absolute terminal_owner restriction is not lifted by irrelevant recovery evidence. For simultaneous proof failures this candidate chooses anchor, authority, commitment precedence in the recovery path; this is a model choice for review, not a claimed upstream decision. No change to strict t_i < t_r < t_b, class-specific recovery, epoch consumption or atomic successor admission.

P1/P2 are cases 33/34. Cases 35–37 test unavailable evidence with mismatches; 38–42 are authenticated negative controls; 43–46 test absolute retirement and additional unavailable binding/commitment fields. The model treats authority and commitment proof statuses as abstract verifier outputs; actual authentication dependencies must be defined by the encoding and consumer. No crypto, anchoring, D4 parser, Solidity consumer, or full D1 activation logic is executed. Independent replay is outstanding for this successor.

## Encoding boundary

Reuse existing JCS/SHA-256 conventions if compatible with the fleet commitment. Bind domain/version, recovery class, registry/subject, fleet epoch, predecessor content address, algorithm and exact replacement key. The concrete leaf serialization, root authentication, field encodings and size-bound treatment remain for Merlini's proposed text and subsequent review. Do not treat an unauthenticated leaf or claimed root as authority. No new normative commitment format is implemented here.

## Baseline and crosswalk

The original 32-case JSON is retained in `recovery-classes-vectors.d5.baseline.json` and at the pinned predecessor commit. The original 20 upstream cases remain at https://github.com/TMerlini/ERCs/blob/3261ffa1d1492c5356e6a4eb703358ec2bae0500/assets/erc-8373/recovery-classes-vectors.json . The existing `compare_upstream.py` remains available for crosswalk checks against that pinned file; this extension is not drop-in input to the upstream checker. The original historical README and results remain available at the predecessor commit.

## License and provenance

The repository owner's original D5 contributions, including the recovery model and conformance vectors, are dedicated to the public domain under CC0 1.0 Universal (SPDX: CC0-1.0). See [LICENSE](LICENSE). This dedication applies only to rights held by the repository owner in this repository; it does not change third-party rights or extend to unrelated repositories or research. Reused upstream materials retain their original provenance and applicable terms. The 46-case conformance suite is unchanged from commit `101dc73f43fa1dff7617db87028abab04e47a1c1` and may be incorporated into ERC-8373's assets under these terms. For scholarly provenance, attribution to chugarchugarr and the pinned source commit is appreciated, not a license condition.
