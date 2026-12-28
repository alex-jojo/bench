---
name: dependency-r08-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory demonstrates that loading the account dictionary (`load_dictionary`), expanding the store group (`expand_store`), mapping lines (`map_lines`), and publishing (`publish`) in sequence successfully produces the required output (`mapped_rows`) for the "Reporting-line detail" work order.  

**Observations Establish:**  
- **Necessary Steps:** `load_dictionary` must be called first to attach the account dictionary, as its absence would prevent mapping.  
- **Order Dependency:** `expand_store` is required before `map_lines`, as the store expansion provides context for mapping.  
- **Final Output:** `publish` confirms the worksheet meets the deliverable when `mapped_rows` is present.  

**Untested Possibility:**  
Could `expand_account` or `expand_period` replace `expand_store` in the sequence? The trajectory does not test this, so it remains unverified.  

**Evidence Rules Out:**  
- Reusing previously applied tools (e.g., `aggregate` or `index_accounts`) would void the candidate, as per the "single-use" rule.  
- Skipping `load_dictionary` would leave the worksheet without the account dictionary, making `map_lines` inapplicable.  

**Alternative Explanation:**  
The success hinges on the correct order of `load_dictionary` → `expand_store` → `map_lines` → `publish`, but other valid sequences (e.g., `expand_account` first) might also work if they provide the necessary context for mapping.
