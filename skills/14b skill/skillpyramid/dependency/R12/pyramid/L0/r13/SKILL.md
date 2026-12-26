---
name: dependency-r12-r13
description: |
  Provisional Skill: **Account Expansion Precedence for Period Processing**
---

### Provisional Skill: **Account Expansion Precedence for Period Processing**

**Supported Rules & Observations:**
- **Observation R13**: Expanding the account (`expand_account`) successfully produced `account_expanded` and did not void the candidate. This establishes that account expansion is a valid initial step when `account_index` is present in the starting stock.
- **Observation R13**: Attempting to expand the period (`expand_period`) immediately after account expansion resulted in an irreversible candidate void. This rules out the possibility of directly expanding the period without additional prerequisites, even though `account_expanded` was available.

**Applicability:**
- **Valid Path**: `expand_account` must be completed before attempting period-related operations (e.g., `expand_period`). This aligns with the requirement to materialize the period key, which may depend on account-level data being resolved first.
- **Untested Possibilities**: The failure of `expand_period` could be due to missing prerequisites such as:
  - Mapping source rows to reporting lines (`map_lines`) to generate `mapped_rows`.
  - Attaching a dictionary (`load_dictionary`) to resolve period keys.
  - Aggregation (`aggregate`) requiring `mapped_rows` as input.
- **Unresolved Cases**: The trajectory does not confirm whether `expand_period` could succeed if these prerequisites were met. A single example (R13) cannot establish that `expand_period` is universally invalid or always dependent on specific steps.

**Alternative Explanations Preserved:**
- The failure of `expand_period` might stem from missing `source_rows` (not explicitly mapped in R13) or incomplete dictionary data. Without testing these dependencies, their role remains speculative.
