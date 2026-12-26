

**Rule 1: Relationship Classification**
- Direct: Track AB/CD/BE is present.
- Indirect: Stations are connected via other tracks.
- Disconnected: No path exists between stations.

**K1 (AB) Rules**
- Direct: Remove AB (success H07 step 1)
- Indirect: Add DE (success H07 step 6)
- Disconnected: Add AB (failure H01 step 3)

**K3 (BE) Rules**
- Direct: Remove BE (failure H02 step 1)
- Indirect: Add CE (failure H02 step 1)
- Disconnected: Add BE (failure H03 step 2)

**Consistency Constraint**
Same button/relationship pair must apply the same edit across all states. Inconsistent edits like K2's conflicting indirect actions (add BC vs. DE) or disconnected actions (add BC vs. remove AE) are explicitly noted with evidence.
