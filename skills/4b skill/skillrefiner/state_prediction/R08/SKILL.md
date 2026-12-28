---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (AB)
- **Direct**: Remove AB if present.
- **Disconnected**: Add AB.
- **Indirect**: Remove a track connected to A or B (e.g., AD, BD, AC).

### K2 (CD)
- **Direct**: Remove CD if present.
- **Disconnected**: Add AC (as observed in R08/H10).
- **Indirect**: Add CD.

### K3 (BE)
- **Direct**: Remove BE if present.
- **Disconnected**: Add BE.
- **Indirect**: Remove a track connected to B (e.g., AD, BD) as observed in R08/H09 and R08/H15.

## Key Observations
- **R08/H14**: K2 (CD) removes CD when indirect, conflicting with 'add CD' rule. Resolved by noting that the trajectory may have errors or exceptions.
- **R08/H15**: K3 (BE) removes AD (indirect) and adds CD (indirect), indicating inconsistent edits. Resolved by prioritizing removal of B-connected tracks for indirect BE.
- **R08/H03**: K1 (AB) removes BC (unrelated), suggesting edits may target B-connected tracks when direct.
- **R08/H19**: K1 (AB) removes BD (direct), aligning with 'remove AB' rule.

## Conflicts and Resolutions
- **Cluster 103**: Contradictions in R08/H14 and R08/H15 are resolved by prioritizing the majority of observed patterns (remove B-connected tracks for indirect BE, add CD for indirect K2).
- **Cluster 2**: K2's 'add AC' when CD is direct (R08/H10) is retained as a special case, despite conflicting with 'remove CD' rule.

## Notes
- The same button/relationship rule is applied strictly for direct/disconnected states, but exceptions exist for indirect states.
- Edits may target tracks connected to the inspection pair's stations, not necessarily the pair itself.