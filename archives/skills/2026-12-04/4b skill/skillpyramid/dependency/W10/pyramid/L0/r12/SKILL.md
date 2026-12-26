---
name: dependency-w10-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `shape_joint` tool requires both the `treated_core` and `form_core` outputs to proceed. However, the trajectory shows that `shape_joint` failed due to a missing prerequisite, despite both required inputs being available (`treated_core` from starting stock and `form_core` from prior processing). This suggests an untested possibility: the `shape_joint` tool may depend on an additional, unobserved input (e.g., `assemble_unit` or a hidden dependency) not explicitly stated in the tool's description.  

**Observed Conditions:**  
- `treated_core` is present in starting stock.  
- `form_core` is produced via `form_core` tool.  
- `assemble_unit` is completed but not required for `shape_joint`.  
- `shape_joint` fails with `terminal_cause: missing_processing_prerequisite`, indicating a missing input not accounted for in the tool’s documented requirements.  

**Untested Possibility vs. Evidence:**  
- **Untested:** `shape_joint` may require an implicit input (e.g., `assemble_unit`) not listed in its description.  
- **Evidence Rules Out:** `shape_joint` does not require `assemble_unit` (as it is not part of its `produces` or `requires` fields).  

**Alternative Explanation:**  
The failure could stem from a system-level constraint (e.g., resource allocation, tool-specific state) not captured in the tool’s documentation, rather than a missing input. The `shape_joint` tool’s success depends on factors beyond the explicitly listed prerequisites.
