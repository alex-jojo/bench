---
name: dependency-r06-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that `expand_account` is a valid, irreversible operation that successfully expands the account group (producing `account_expanded`), but `load_dictionary` is problematic, causing the work order to end with a candidate void.  

**Established Conditions:**  
- `expand_account` is effective and does not void the candidate.  
- `load_dictionary` fails irreversibly, ruling out its success in this context.  
- `source_rows` (the required output) remains unachieved, as no mapping or aggregation steps have been completed.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** The dictionary might have been improperly attached (e.g., missing keys) or the `load_dictionary` tool requires additional prerequisites (e.g., a specific format).  
- **Ruled-Out:** The dictionary was not missing, as it was in the starting stock (`dictionary_attached`).  

**Alternative Explanations:**  
- The failure could stem from a conflict between the dictionary and existing data, not a missing resource.  
- The order of operations (e.g., expanding accounts before loading the dictionary) might be critical, though this is unverified.  

**Applicability:**  
- Use `expand_account` when expanding account groups is needed.  
- Avoid `load_dictionary` unless its failure is resolved (e.g., by reordering operations or verifying dictionary compatibility).  
- Always ensure `source_rows` is mapped/aggreated before publishing.
