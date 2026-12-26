---
name: dependency-r12-r20
description: |
  Provisional Skill: **Expand Store and Period Groups to Enable Source Rows for Publication**
---

### Provisional Skill: **Expand Store and Period Groups to Enable Source Rows for Publication**

**Supported Rules and Applicability:**
- **Observations from Trajectory R20** establish that:
  - Expanding the `store` and `period` groups (steps 2–3) makes `source_rows` available in the worksheet.
  - The deliverable requires `source_rows` (original postings with metadata), which is directly achievable via expansion without further processing.
  - Applying `map_lines` (step 4) **replaces** `source_rows` with `mapped_rows`, invalidating the deliverable. This operation is **unnecessary** and **harmful** when the target is `source_rows`.

- **Untested Possibility**: Whether `expand_account` or `index_accounts` are required for `source_rows` in this configuration (not ruled out by evidence).
- **Ruled-Out Possibility**: Aggregation or mapping are required for publication when `source_rows` is already available (confirmed by the failed publication after mapping).

**Unresolved Cases:**
- Whether `load_dictionary` or `index_accounts` are prerequisites for `expand_period`/`expand_store` (not tested in this trajectory).
- If `source_rows` could be invalidated by other operations (e.g., `aggregate`) not tested here.

**Action Plan for Future Tasks:**
1. **Expand `store` and `period` groups** to unlock `source_rows`.
2. **Skip mapping and aggregation** if the deliverable explicitly requires `source_rows`.
3. **Publish immediately** once `source_rows` is available and no conflicting operations have been applied.
