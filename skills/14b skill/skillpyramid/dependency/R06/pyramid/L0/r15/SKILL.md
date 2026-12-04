---
name: dependency-r06-r15
description: |
  Provisional Skill: **Prerequisite Expansion for Mapping**
---

### Provisional Skill: **Prerequisite Expansion for Mapping**

**Observations from Trajectory R15**:
- Attempting `map_lines` without `source_rows` in available outputs caused irreversible failure (candidate voided). 
- `source_rows` are not present in the initial `starting_stock` or available outputs until explicitly expanded via `expand_store`.

**Supported Rule**:
- **`map_lines` requires `source_rows` as a prerequisite**. These rows are only accessible after expanding the store group (`expand_store`), which produces `store_expanded` and exposes `source_rows`.

**Applicability**:
- If `source_rows` are missing, `map_lines` cannot be applied. This aligns with the system's rule that operations with missing prerequisites void the candidate.

**Untested Possibility**:
- Whether `expand_store` could be bypassed if `source_rows` were already present in the base worksheet (not confirmed here).

**Unresolved Cases**:
- No evidence confirms whether `expand_store` is required to unlock `source_rows` or if alternative expansions (e.g., `expand_account`) could achieve the same. 

**Cited Trajectory**:
- R15: `map_lines` failed due to missing `source_rows`, which were never generated in the observed steps.
