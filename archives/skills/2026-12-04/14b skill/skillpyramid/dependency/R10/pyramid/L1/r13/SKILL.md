---
name: dependency-r10-r13
description: |
  Provisional Skill: Prerequisite Checks for Expansion Operations
---

### Provisional Skill: Prerequisite Checks for Expansion Operations

**Supported Rules:**
- **Expansion Dependencies:** Expanding groups (e.g., `expand_account`, `expand_period`, `expand_store`) requires verifying that prerequisite outputs (e.g., `mapped_rows`, `account_index`) are available. The failure of `expand_account` in trajectory **R13** confirms that attempting expansion without required prerequisites voids the candidate.
- **Store Expansion Independence:** `expand_store` succeeded without prior processing, suggesting it may not depend on `mapped_rows` or `account_index` (unlike `expand_account`).

**Applicability:**
- Before applying any expansion tool, inspect available outputs to confirm prerequisites are met. For example, `expand_account` likely requires [reuse skill: index-accounts-for-account-index | when: generate account_index | provides: account_index] (produced by `index_accounts`) or `mapped_rows` (produced by `map_lines`), which were absent in **R13**.

**Unresolved Cases:**
- Alternative explanations exist for why `expand_account` failed: 
  - **Untested Possibility:** The `dictionary_attached` (a starting stock item) might need to be used with [reuse skill: index-accounts-for-account-index | when: generate account_index | provides: account_index] first to generate `account_index`, which could then enable `expand_account`.
  - **Evidence-Ruled-Out Possibility:** The failure was not due to missing work units or calls (resources were sufficient) but specifically due to missing prerequisites.

**Observations Cited:**
- Trajectory **R13** shows `expand_store` succeeded with only `base_worksheet` and `dictionary_attached` present, while `expand_account` failed despite similar resource availability, indicating distinct dependencies.
