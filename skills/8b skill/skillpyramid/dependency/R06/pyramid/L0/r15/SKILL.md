---
name: dependency-r06-r15
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Mapping Requires Source Rows**  
- **Rule**: `map_lines` must only be applied if `source_rows` is present in `available_outputs`.  
- **Applicability**: Valid when `source_rows` is a prerequisite for `mapped_rows` (as implied by the tool's output dependency).  
- **Unresolved Case**: If `source_rows` is absent and no tool generates it, `map_lines` will fail, voiding the candidate.  
- **Evidence**: Trajectory R15 shows `map_lines` triggered a `candidate_void` due to missing `source_rows` (initially missing outputs included `source_rows`).  
- **Alternative Explanation**: `source_rows` might be implicitly derived from `base_worksheet` or another untested tool, but the provided tools do not produce it.  

### Observations:  
- **Confirmed**: `map_lines` failure directly caused task abandonment.  
- **Rules Out**: No tool in the provided set generates `source_rows`, making it a critical missing prerequisite.  
- **Limitation**: A single failure does not establish a universal "always" rule; `source_rows` might exist in other contexts.  

This skill emphasizes prerequisite validation to avoid irreversible failures.
