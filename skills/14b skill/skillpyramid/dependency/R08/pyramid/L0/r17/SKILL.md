---
name: dependency-r08-r17
description: |
  Provisional Skill: Dictionary-Driven Mapping for Reporting Lines
---

### Provisional Skill: Dictionary-Driven Mapping for Reporting Lines

**Supported Rules:**
- **Load dictionary first**: The `load_dictionary` tool must be executed before `map_lines` to ensure account mappings are defined. This is confirmed by the successful attachment of `dictionary_attached` in step 2, which precedes any mapping attempt.
- **Map lines to meet deliverable**: The required output `mapped_rows` is produced by `map_lines`, which depends on `source_rows` (present in starting_stock) and the loaded dictionary. This aligns with the work order's goal of assigning reporting lines to postings.

**Applicability:**
- This sequence applies when the deliverable is `mapped_rows` and the worksheet includes `source_rows` but lacks `dictionary_attached`. The trajectory shows that failing to load the dictionary (step 2) would prevent valid mapping, while skipping `map_lines` (as in the failed aggregate step) violates the dependency chain.

**Unresolved Cases:**
- **Aggregation dependency**: The failed `aggregate` call (step 4) suggests that aggregating `store_totals` may require `mapped_rows` as input, but this is untested in the trajectory. The evidence only rules out aggregating without prior mapping.
- **Alternative paths**: The trajectory does not confirm whether `publish` could succeed with only `mapped_rows` (the deliverable) without aggregation. This remains an open possibility.

**Cited Observations:**
- Trajectory R17: `load_dictionary` (step 2) successfully attaches the dictionary, enabling subsequent mapping.
- Trajectory R17: Attempting `aggregate` (step 4) fails due to irreversible voiding, indicating missing prerequisites (likely `mapped_rows` or `store_expanded`).
