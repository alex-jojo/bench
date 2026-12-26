---
name: dependency-r05-r17
description: |
  Provisional Skill: Mapping Precedence and Prerequisite Validation
---

### Provisional Skill: Mapping Precedence and Prerequisite Validation

**Supported Rules:**
- **Load dictionary before mapping:** The trajectory shows that `load_dictionary` must be completed before `map_lines` can be applied, as the dictionary is required for assigning reporting lines to accounts. This is inferred from the successful `load_dictionary` step (Step 2) preceding the failed `aggregate` attempt (Step 4), which likely required mapped data.
- **Map before aggregate:** Aggregation (`aggregate`) requires `mapped_rows` as input (since aggregation replaces `mapped_rows` with `store_totals`). The failure in Step 4 (voiding the candidate) confirms that `aggregate` cannot be applied without first generating `mapped_rows` via `map_lines`.

**Applicability:**
- This skill applies when the deliverable requires `mapped_rows` (as in this task). If the deliverable instead required `store_totals`, aggregation would be necessary after mapping. However, this example does not test that scenario.

**Unresolved Cases:**
- **Necessity of `load_dictionary`:** While the trajectory shows `load_dictionary` was performed, it is unclear if this step is strictly required for `map_lines` or if the `account_index` in starting_stock could suffice. This remains untested.
- **Alternative paths to `mapped_rows`:** The trajectory does not confirm whether `map_lines` is the only way to generate `mapped_rows` (e.g., could `source_rows` be modified directly?).

**Evidence Summary:**
- **Ruled out:** Applying `aggregate` without prior `mapped_rows` (Step 4 failure).
- **Untested:** Whether `load_dictionary` is redundant if `account_index` is already present; whether `map_lines` can be skipped if `mapped_rows` already exists. 

**Trajectory ID:** R17  
**Observation Key:** Attempting `aggregate` without `mapped_rows` voids the candidate.
