---
name: dependency-r10-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The application of the `index_accounts` tool in the trajectory R12 results in a **candidate void** when applied after expanding `period` and `account` groups but before ensuring `source_rows` are fully processed or validated. This establishes that **index_accounts cannot be used in this context** without additional prerequisites (e.g., store expansion or source_row validation), which are not met in this case.  

**Observed Rules:**  
- **Evidence rules out:** `index_accounts` is invalid here due to a prerequisite failure, even though `source_rows` is available. The tool’s single-use nature voids the candidate, ending the order.  
- **Untested possibility:** Whether expanding `store` first (instead of `period`) or validating `source_rows` before `index_accounts` could resolve the failure.  

**Alternative Explanations:**  
- The failure might stem from a conflict between expanded groups (e.g., `period_expanded` and `account_expanded`) or unmet implicit dependencies (e.g., store-level data).  
- The tool’s design may require `store_expanded` to be active alongside `period_expanded` and `account_expanded` for successful execution.  

**Applicability:**  
This skill applies to scenarios where `index_accounts` is applied without ensuring all required group expansions (e.g., `store_expanded`) or source data validation. The trajectory confirms that this approach is invalid, but alternative paths (e.g., reordering expansions) remain untested.
