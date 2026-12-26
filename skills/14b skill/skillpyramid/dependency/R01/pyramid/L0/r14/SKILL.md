---
name: dependency-r01-r14
description: |
  Provisional Skill: Period Expansion and Indexing Prerequisites
---

### Provisional Skill: Period Expansion and Indexing Prerequisites

**Observations Established:**
- Expanding the period group (`expand_period`) is a valid early step when the worksheet lacks period structure (observed in step 2 of trajectory R14).
- Applying `index_accounts` without ensuring prerequisite outputs (e.g., `dictionary_attached` or `account_expanded`) results in irreversible voiding of the candidate (step 4 of R14).

**Untested Possibility vs. Ruled-Out Cases:**
- **Ruled Out:** Directly applying `index_accounts` without first attaching the account dictionary (`load_dictionary`) or expanding account groups (`expand_account`) is invalid in this context.
- **Untested:** Whether expanding account or store groups first would enable `index_accounts` to succeed (trajectory R14 does not test this path).

**Applicability and Alternatives:**
- **Supported Rule:** Period expansion is a necessary preprocessing step when period data is exposed but ungrouped.
- **Unresolved Cases:** The exact dependency chain for `index_accounts` remains ambiguous. It may require `dictionary_attached` or `account_expanded` (or both), but this trajectory does not confirm which. Alternative workflows (e.g., `load_dictionary` → `expand_account` → `index_accounts`) are plausible but untested here.

**Cited Evidence:** Trajectory R14 (steps 2–4), where `expand_period` succeeded but `index_accounts` failed due to missing prerequisites.
