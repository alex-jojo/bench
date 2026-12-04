---
name: dependency-r09-r12
description: |
  Provisional Skill: Dictionary Attachment Workflow
---

### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
To attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed before invoking `load_dictionary`. This establishes the prerequisite linkage between account indexing and dictionary attachment.

**Applicability:**  
Observed in trajectory **R12**: After expanding the account group (`expand_account`), the agent attempted `load_dictionary` directly, which caused a permanent candidate void. This rules out skipping `index_accounts` as a valid path. The evidence suggests `index_accounts` (producing `account_index`) is a required prerequisite for `load_dictionary`.

**Unresolved Cases:**  
- Whether other operations (e.g., `map_lines`, `aggregate`) might also influence `load_dictionary` success.  
- If `index_accounts` is universally required for `load_dictionary` across all cases (this single example cannot confirm an "always" rule).

**Alternative Explanations Preserved:**  
The failure in R12 might also stem from missing resources or invalid input data, but the trajectory explicitly shows `index_accounts` was never executed before `load_dictionary`, making it the most likely culprit.
