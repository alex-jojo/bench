---
name: dependency-r08-r08
description: |
  Provisional Skill: Group Expansion for Source Rows Availability
---

### Provisional Skill: Group Expansion for Source Rows Availability

**Supported Rule**  
When the required deliverable is `source_rows` and the starting_stock includes `account_index` and `dictionary_attached`, expanding the outermost groups (`expand_account`, `expand_period`, `expand_store`) in sequence will make `source_rows` available for publication. This approach achieves the target in 4 calls, avoiding unnecessary steps like `map_lines` or `aggregate`.

**Applicability**  
This rule applies specifically to work orders where:  
1. `source_rows` is the required output.  
2. `account_index` and `dictionary_attached` are already present in starting_stock.  
3. The deliverable does not require mapping or aggregation (e.g., `source_rows` is directly accessible via group expansion).  

**Unresolved Cases**  
- **Alternative Paths**: If `source_rows` is not available after group expansion (e.g., in a different trajectory), additional steps like `map_lines` or `load_dictionary` may be required.  
- **Group Dependencies**: The order of expansion (e.g., `expand_period` before `expand_account`) may vary based on nested group structures, which are not universally predictable.  

**Evidence**  
- Trajectory **R08** demonstrates that expanding `account`, `period`, and `store` groups sequentially (steps 1–3) results in `source_rows` becoming available (step 3), enabling successful publication (step 4).  
- The terminal outcome confirms this path is optimal (`minimum_total_calls` = 4, `success_and_optimal` = true).  

**Caveat**  
This rule is provisional and instance-specific. It does not establish an "always" rule, as other configurations (e.g., missing `account_index` or requiring mapping) would necessitate different processing steps.

``` 

```text
[reuse skill: expand-group-to-materialize-key | when: expand_account | provides: account_expanded]
[reuse skill: expand-group-to-materialize-key | when: expand_period | provides: period_expanded]
[reuse skill: expand-group-to-materialize-key | when: expand_store | provides: store_expanded]
