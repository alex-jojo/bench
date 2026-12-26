---
name: dependency-r07-r20
description: |
  Provisional Skill: Store Expansion for Source Rows
---

### Provisional Skill: Store Expansion for Source Rows

**Observations Establish:**  
In trajectory R20, the `source_rows` output became available **only after** the `expand_store` tool was executed (step 3). This indicates that expanding the store group is a prerequisite for generating the required `source_rows` deliverable. The sequence of steps—`index_accounts` → `expand_account` → `expand_store`—was necessary to unlock `source_rows`, though the final publication failed despite this.

**Untested Possibility vs. Ruled-Out Cases:**  
- **Ruled Out:** Expanding the account (`expand_account`) or period (`expand_period`) groups alone does not generate `source_rows`. These steps only produced intermediate outputs (`account_expanded`, `period_expanded`) without fulfilling the deliverable.  
- **Untested:** Whether alternative sequences (e.g., skipping `expand_account` or reordering expansions) could still generate `source_rows` remains unproven. This trajectory does not test such variations.

**Applicability & Limitations:**  
This rule applies to this instance but cannot be generalized as an "always" rule. A single example cannot confirm universal dependencies. Future tasks may require testing if `expand_store` is strictly necessary or if other combinations (e.g., with `map_lines`) could achieve the same outcome.  

**Cited Evidence:**  
- Trajectory R20, step 3: `expand_store` → `source_rows` added to `available_outputs`.  
- Terminal failure: Publication rejected despite `source_rows` being present, suggesting additional unmet requirements (e.g., aggregation or mapping).
