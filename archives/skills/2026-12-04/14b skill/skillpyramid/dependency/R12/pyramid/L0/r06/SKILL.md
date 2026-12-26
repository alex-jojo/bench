---
name: dependency-r12-r06
description: |
  Provisional Skill: `map_lines` Dependency on `index_accounts` and `load_dictionary`
---

### Provisional Skill: `map_lines` Dependency on `index_accounts` and `load_dictionary`

**Supported Rule**:  
For deliverables requiring `mapped_rows`, the sequence **`index_accounts` → `load_dictionary` → `map_lines`** is necessary to establish account mappings and reporting line assignments. This was confirmed in trajectory **R06**, where these steps completed successfully before publication.

**Applicability**:  
- **Prerequisites**: `index_accounts` (to link source accounts to supplier keys) and `load_dictionary` (to attach the account dictionary) must precede `map_lines`.  
- **Observations**: Trajectory R06 achieved `mapped_rows` only after completing these three steps, with no conflicts or voided operations.  

**Unresolved Cases**:  
- **Untested Possibilities**: Could `load_dictionary` precede `index_accounts`? (Not ruled out here, but trajectory R06 followed the above order.)  
- **Alternative Paths**: Other workflows might bypass `load_dictionary` if the dictionary is already attached, but this case assumes it is not.  

**Evidence from R06**:  
- `index_accounts` created `account_index` (observed in step 1).  
- `load_dictionary` attached the dictionary (step 2).  
- `map_lines` used both prerequisites to produce `mapped_rows` (step 3).  
- Publication succeeded only after all required outputs were present.  

**Note**: This rule applies to this instance but cannot be generalized without testing other trajectories.
