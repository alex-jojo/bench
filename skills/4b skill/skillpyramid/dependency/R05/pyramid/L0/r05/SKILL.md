---
name: dependency-r05-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that loading the dictionary (`load_dictionary`), expanding the store (`expand_store`), and applying `map_lines` are sufficient to generate the required output `mapped_rows` for the "Reporting-line detail" work order. The successful publication (`publish`) validates that these steps meet the deliverable criteria when executed in sequence.  

**Observed Rules:**  
- **Necessary Steps:** `load_dictionary` must be applied first to attach the account dictionary, as its absence would prevent `map_lines` from functioning.  
- **Order Dependency:** `expand_store` is required before `map_lines` to ensure `source_rows` and `store_expanded` are available for mapping.  
- **Publication Trigger:** `publish` is valid once `mapped_rows` is produced, as confirmed by the terminal `task_success: true`.  

**Untested Possibility:**  
Expanding an account group (`expand_account`) or period group (`expand_period`) before `map_lines` might also yield `mapped_rows` if those expansions provide the necessary context. However, the trajectory does not test this alternative path, so it remains unverified.  

**Alternative Explanation:**  
The success of the trajectory could rely on the pre-existing `account_expanded` and `period_expanded` outputs, which might have been implicitly available without explicit expansion. This suggests that some grouping expansions might be optional if their outputs are already present in the base worksheet.  

**Applicability:**  
This skill applies to work orders requiring mapping of source accounts to reporting lines, provided the dictionary is loaded and the necessary grouping expansions are available or executed.
