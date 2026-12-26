---
name: dependency-r11-r11
description: |
  Provisional Skill: Prerequisite Validation for Store Expansion
---

### Provisional Skill: Prerequisite Validation for Store Expansion

**Supported Rule**:  
Expanding the store group (`expand_store`) requires ensuring that prerequisite outputs (e.g., `mapped_rows`, `account_index`, or `dictionary_attached`) are available. In trajectory **R11**, the attempt to call `expand_store` after `load_dictionary` and `index_accounts` failed, indicating that the worksheet lacked necessary preconditions for store expansion at that stage.

**Applicability**:  
- **Untested Possibility**: The store expansion might succeed if preceded by `map_lines` (to generate `mapped_rows`) or other dependencies not tested here.  
- **Evidence-Ruled-Out Case**: Directly calling `expand_store` without verifying prerequisites (e.g., missing `mapped_rows` or unresolved group exposure) voids the candidate, as observed in R11 (step 4).

**Unresolved Cases**:  
- Whether `expand_store` depends on `map_lines` or `aggregate` is unconfirmed.  
- The exact prerequisites for "exposed store groups" are not explicitly documented in the tool descriptions.  

**Observations**:  
- Trajectory **R11** shows `expand_store` fails when called prematurely (step 4), even after `load_dictionary` and `index_accounts`.  
- The worksheet’s `available_outputs` at failure did not include `mapped_rows` or `store_expanded`, suggesting incomplete processing.  

**Actionable Insight**:  
Before invoking `expand_store`, verify that all required intermediate outputs (e.g., `mapped_rows`, `account_index`, `dictionary_attached`) are present and that the store group is explicitly exposed. This avoids candidate voiding and aligns with the "single-use processing" constraint.
