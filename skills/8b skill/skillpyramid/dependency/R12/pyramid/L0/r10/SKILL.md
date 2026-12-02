---
name: dependency-r12-r10
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Mapping Requires Dictionary and Group Expansions**  
- **Supported Rule**: To produce `mapped_rows` (required for publication), the dictionary must be loaded (`load_dictionary`), and the outermost group expansions (`expand_store`, `expand_period`) must be completed before invoking `map_lines`.  
- **Applicability**: This sequence is critical in this instance because `map_lines` depends on the dictionary for account-line assignments and requires expanded groups to access source data.  
- **Unresolved Cases**: Other group expansion orders (e.g., `expand_period` before `expand_store`) might work in different configurations, but this trajectory validates the necessity of `load_dictionary` and outermost group expansions.  
- **Evidence**: Trajectory R10 shows `load_dictionary` and `expand_store`/`expand_period` precede `map_lines`, which generates `mapped_rows` (confirmed by `available_outputs` in step 4). Skipping these steps would void the candidate (as per tool constraints).  

**Caveats**:  
- A single example does not confirm this is the only valid sequence.  
- If `dictionary_attached` is already present, `load_dictionary` might be redundant, but this trajectory explicitly includes it.  
- Publication is valid only when `mapped_rows` is available, as observed in step 5.
