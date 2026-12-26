---
name: dependency-r01-r15
description: |
  Provisional Skill: **Ensure `source_rows` Availability Before Mapping**
---

### Provisional Skill: **Ensure `source_rows` Availability Before Mapping**

**Supported Rules:**
- **Mapping Dependency:** The `map_lines` tool requires `source_rows` as a prerequisite. Attempting `map_lines` without `source_rows` voids the candidate (observed in step 4 of trajectory R15).
- **Expansion Necessity:** `source_rows` are not present in the initial `starting_stock` (missing_outputs list in R15). To obtain them, an expansion operation (e.g., `expand_account`, `expand_store`, or `expand_period`) must be performed first, as these operations generate structured data that may include `source_rows`.

**Applicability:**
- **Mandatory Check:** Before invoking `map_lines`, inspect the worksheet to confirm `source_rows` are available. If absent, prioritize expansions to unlock them.
- **Resource Efficiency:** Expansions and mappings consume work units. Use the fewest necessary expansions to satisfy prerequisites for downstream tools.

**Unresolved Cases:**
- **Alternative Expansion Paths:** While `expand_account` is a logical candidate to generate `source_rows`, the evidence does not confirm whether `expand_period` or `expand_store` could also yield `source_rows`. This remains untested in R15.
- **Dictionary Attachment Timing:** The `load_dictionary` step in R15 was successful, but its relationship to `map_lines` (e.g., whether the dictionary is required for mapping) is not explicitly validated in this trajectory.

**Observations from R15:**
- `map_lines` failed due to missing `source_rows` (step 4).
- `source_rows` were not in `starting_stock` (initially_missing_outputs list).
- `load_dictionary` did not resolve the missing `source_rows` prerequisite.
