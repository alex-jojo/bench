---
name: dependency-r11-r06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
**"Assign reporting lines to source accounts via dictionary loading, indexing, and mapping."**  

**Observations establish:**  
- The sequence `load_dictionary → index_accounts → map_lines` produces `mapped_rows` (required output) with 100% success in this trajectory.  
- `publish` was accepted after `mapped_rows` was generated, confirming the worksheet met the deliverable.  

**Untested possibility vs. ruled-out:**  
- **Ruled out:** Using `aggregate` or `expand_*` tools (e.g., `store_expanded`) before `map_lines` would violate the "only missing processing needed" rule, as these are unrelated to reporting-line assignment.  
- **Untested:** Alternative mappings (e.g., using `map_lines` without `index_accounts`) could theoretically work, but this trajectory confirms `index_accounts` is necessary for valid mappings.  

**Alternative explanations preserved:**  
- The success of `map_lines` might depend on the dictionary's structure, which is not fully specified here.  
- `publish` could fail in other cases due to missing prerequisites (e.g., `dictionary_attached` not being present), but this trajectory confirms all dependencies were met.  

**Applicability:**  
This skill applies to work orders requiring reporting-line assignment when a dictionary and account index are available.
