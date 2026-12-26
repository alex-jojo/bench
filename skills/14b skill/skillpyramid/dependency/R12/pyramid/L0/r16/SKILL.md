---
name: dependency-r12-r16
description: |
  Provisional Skill: Load Dictionary Before Indexing or Mapping
---

### Provisional Skill: Load Dictionary Before Indexing or Mapping

**Observations:**
- In trajectory **R16**, the agent failed at `map_lines` after completing `expand_period` and `index_accounts` but **without** first calling `load_dictionary`. The failure resulted in irreversible voiding of the candidate, indicating a missing prerequisite.
- The `load_dictionary` tool produces `dictionary_attached`, which is not explicitly listed as a prerequisite for `index_accounts` or `map_lines` in the tool descriptions. However, the failure suggests a dependency on the dictionary being attached **before** these steps.

**Supported Rules:**
- **Necessary Precondition:** The `load_dictionary` operation must be completed **before** `index_accounts` or `map_lines` if the worksheet lacks the `dictionary_attached` output. This is inferred from the failure in R16, where the absence of `dictionary_attached` likely caused `map_lines` to fail.
- **Order Dependency:** The sequence `load_dictionary → index_accounts → map_lines → aggregate` is required to generate `store_totals` without voiding the candidate.

**Unresolved Cases:**
- **Untested Possibility:** The `load_dictionary` step might not always be required if the worksheet already includes the dictionary via `starting_stock`. This case is untested in the provided trajectory.
- **Alternative Explanation:** The failure at `map_lines` could also stem from an invalid mapping configuration (e.g., missing `source_rows` or `account_index`), though `source_rows` were present and `account_index` was completed in R16.

**Applicability:**
- This skill applies to work orders requiring `mapped_rows` or `account_index` when the `dictionary_attached` output is not preloaded in `starting_stock`. It avoids irreversible failures by prioritizing `load_dictionary` early in the workflow.
