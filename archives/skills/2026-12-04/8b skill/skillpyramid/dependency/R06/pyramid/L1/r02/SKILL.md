---
name: dependency-r06-r02
description: |
  Provisional Skill: Period Expansion for Target Output using shared group expansion
---

### Provisional Skill: Period Expansion for Target Output

**Supported Rule:**  
If the required output is `period_expanded` and it is not already present in `available_outputs`, apply the [reuse skill: direct-group-expansion | when: period | provides: expand period] to materialize the period key. This directly produces the necessary output for the target deliverable.  

**Applicability:**  
This rule applies when the work order explicitly requires `period_expanded` (e.g., "Hand off the worksheet with the period key materialized") and the initial `starting_stock` does not include it. The trajectory confirms that the shared group expansion skill generates `period_expanded` as a standalone output, bypassing dependencies on other tools like `map_lines` or `aggregate`.  

**Unresolved Cases:**  
- **Alternative Path:** If the target required aggregation (`store_totals`) or mapping (`mapped_rows`), this trajectory’s steps (e.g., `expand_account`, `expand_period`) would not suffice. However, the evidence here rules out such scenarios for this instance.  
- **Tool Reusability:** The `expand_period` tool is single-use; reapplying it after `period_expanded` is available would void the candidate (as per the "processing is single-use" constraint).  

**Citation:**  
Trajectory `R02` demonstrates that the shared group expansion skill directly produces `period_expanded` (step 3), enabling successful publication (step 4). The `period_expanded` output is explicitly listed as a required deliverable, and the tool’s output matches this requirement.  

**Note:** This example does not establish a universal "always" rule. Other workflows may require additional steps (e.g., `load_dictionary` or `index_accounts`) depending on the target’s complexity.
