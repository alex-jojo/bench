---
name: dependency-r09-r16
description: |
  Provisional Skill for Work Order Processing
---

### Provisional Skill for Work Order Processing

**Supported Rule:**  
When `map_lines` is executed, the `dictionary_attached` output must be present to avoid voiding the candidate. This was observed in trajectory **R16**, where the attempt to call `map_lines` resulted in an irreversible failure (`candidate_void`) after `index_accounts` but before `load_dictionary`. The available outputs at that step included `source_rows` (prerequisite for `map_lines`), but **not** `dictionary_attached`, suggesting the dictionary was untested as a prerequisite.

**Applicability:**  
- **Required Dependency:** If `map_lines` is to be used, `load_dictionary` must be called first to attach the account dictionary, as inferred from the failure in R16.  
- **Alternative Explanations:** The failure could theoretically stem from untested prerequisites (e.g., missing `period_expanded` or `store_expanded`), but these were explicitly present in the initial `starting_stock`. The absence of `dictionary_attached` in available outputs at step 4 directly correlates with the failure, making it the most plausible untested dependency.

**Unresolved Cases:**  
- **Untested Possibility:** The `dictionary_attached` may not be a universal prerequisite for `map_lines` in all work orders. This instance cannot confirm or rule out its necessity in other contexts.  
- **Evidence-Ruled-Out Possibility:** The failure in R16 does not support the claim that `source_rows` was missing or that `index_accounts` was improperly executed, as both were confirmed in the observation.

**Actionable Insight:**  
Always verify the presence of `dictionary_attached` before invoking `map_lines`. If absent, prioritize `load_dictionary` to avoid voiding the candidate. This rule is provisional and derived from a single failure case; further testing is required to confirm its generalizability.
