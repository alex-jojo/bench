---
name: dependency-r06-r17
description: |
  Provisional Skill: Indexing and Mapping Workflow
---

### Provisional Skill: Indexing and Mapping Workflow

**Supported Rules:**
- **Index accounts first:** The `index_accounts` operation must be completed before any mapping or aggregation steps. This establishes the account index required for subsequent processing.
- **Map lines before aggregation:** The `map_lines` operation is a prerequisite for `aggregate`. Without `mapped_rows`, attempting `aggregate` voids the candidate (as seen in step 4 of trajectory R17).

**Applicability:**
- This sequence applies when the deliverable requires `mapped_rows` (e.g., reporting-line detail). If `aggregate` is also needed, it must follow `map_lines`.

**Unresolved Cases:**
- **Alternative paths:** The trajectory does not test whether `map_lines` could be skipped if `mapped_rows` already exists in the starting stock. However, the evidence rules out running `aggregate` without `mapped_rows`.

**Observations from R17:**
- `index_accounts` succeeded (step 2), but `aggregate` failed (step 4) due to missing `mapped_rows`.
- The required output `mapped_rows` was never generated, as `map_lines` was not executed. This confirms the dependency: `map_lines` → `aggregate`.

**Key Takeaway:**  
Always execute `map_lines` after `index_accounts` to produce `mapped_rows` before attempting `aggregate`. Skipping this step voids the candidate.
