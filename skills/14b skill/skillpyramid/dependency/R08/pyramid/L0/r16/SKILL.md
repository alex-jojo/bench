---
name: dependency-r08-r16
description: |
  Provisional Skill: Dictionary Attachment Precedes Mapping
---

### Provisional Skill: Dictionary Attachment Precedes Mapping

**Supported Rule**:  
To apply `map_lines`, the `load_dictionary` operation must first be executed to attach the account dictionary. This is inferred from the failure in trajectory **R16**, where `map_lines` caused an irreversible void despite having `source_rows` and `account_index` available. The absence of `dictionary_attached` in the available outputs at step 4 suggests this prerequisite was unmet.

**Applicability**:  
This rule applies when `map_lines` is required to assign reporting lines, as the dictionary likely provides necessary account-to-line mappings. The evidence rules out proceeding to `map_lines` without `dictionary_attached` in this case.

**Unresolved Cases**:  
- Whether `load_dictionary` is universally required for `map_lines` (this example alone cannot confirm or refute alternative workflows).  
- Whether other prerequisites (e.g., `account_index`) might independently suffice if the dictionary is not used.  

**Observations**:  
- Trajectory **R16** failed at step 4 due to `map_lines` triggering a void, with `dictionary_attached` missing from available outputs.  
- Correct steps would require inserting `load_dictionary` before `map_lines` to satisfy dependencies.  

**Alternative Explanations**:  
- The failure might stem from a different missing prerequisite (e.g., incomplete account expansions), but the absence of `dictionary_attached` is the most directly supported explanation here.
