---
name: dependency-r03-r01
description: |
  Provisional Skill: Expand Store Group for Store Key Materialization
---

### Provisional Skill: Expand Store Group for Store Key Materialization

**Supported Rule**:  
If the required output is `store_expanded` (e.g., for materializing the store key), **expanding the store group** (`expand_store`) is sufficient to fulfill the deliverable, assuming the base worksheet is already present and no additional prerequisites are required. This is evidenced by trajectory **R01**, where `expand_store` directly produced `store_expanded`, enabling successful publication.

**Applicability**:  
- **Observed Conditions**: The base worksheet was present, and no other outputs (e.g., `account_index`, `mapped_rows`) were needed.  
- **Action**: `expand_store` was applied once, costing 1 work unit and 1 call.  
- **Outcome**: The required `store_expanded` output was achieved, and publication succeeded.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: No need to expand account/period groups or perform mapping/indexing if the deliverable only requires `store_expanded`.  
- **Untested**: Whether `expand_store` alone suffices in cases where the base worksheet lacks nested store groups or requires prior dictionary attachment (`load_dictionary`).  

**Reservations**:  
A single trajectory cannot confirm that `expand_store` is universally sufficient. Alternative explanations (e.g., hidden dependencies on `dictionary_attached` or `source_rows`) remain plausible in other contexts. Always verify initial worksheet state and required outputs before skipping steps.  

**Cited Evidence**:  
- Trajectory **R01** steps 2–4: `expand_store` → `store_expanded` → `publish` succeeded.  
- Terminal outcome: `new_required_outputs_completed` = 1 (matching `store_expanded`).
