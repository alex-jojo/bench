---
name: dependency-r10-r07
description: |
  Provisional Skill: **Index, Map, Aggregate for Store Totals**
---

### Provisional Skill: **Index, Map, Aggregate for Store Totals**

**Supported Rule**:  
To deliver `store_totals`, first index accounts (`index_accounts`), then map lines (`map_lines`), and finally aggregate (`aggregate`). This sequence ensures prerequisites are met:  
- `index_accounts` creates `account_index` (required for mapping).  
- `map_lines` produces `mapped_rows` (required for aggregation).  
- `aggregate` generates `store_totals` (the deliverable).  

**Applicability**:  
This applies when `account_index` and `mapped_rows` are initially missing, as in trajectory **R07** (observed steps 1–3). The starting_stock included expanded groups but not the processed outputs needed for aggregation.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `load_dictionary` affect this sequence? (Not ruled out here; trajectory R07’s success did not require them.)  
- **Evidence-Ruled-Out**: Expansions (`expand_*`) were unnecessary here because their outputs (`account_expanded`, etc.) were already in starting_stock.  

**Alternative Explanations**:  
Other trajectories might require expansions or different ordering if prerequisites are missing. This rule is provisional and specific to cases where `account_index` and `mapped_rows` are not preloaded.  

**Cited Trajectory**: R07 (steps 1–4, terminal success).

## Workflow
1. [reuse skill: inspect-and-validate-prerequisites | when: before index_accounts | provides: prerequisite validation]
2. Execute `index_accounts` to generate `account_index` (required for mapping).  
3. [reuse skill: inspect-and-validate-prerequisites | when: before map_lines | provides: prerequisite validation]
4. Execute `map_lines` to generate `mapped_rows` (required for aggregation).  
5. [reuse skill: inspect-and-validate-prerequisites | when: before aggregate | provides: prerequisite validation]
6. Execute `aggregate` to produce `store_totals` (the deliverable).
