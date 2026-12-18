---
name: avoid-reapplying-expand-group
description: |
  Prevent reapplying single-use group expansion to avoid candidate voiding
---

### Provisional Skill: Avoid Reapplying Single-Use Group Expansion

**Supported Rules:**  
If the required expanded group output (`store_expanded`, `period_expanded`, or `account_expanded`) is already present in `starting_stock` or `available_outputs`, skip calling `expand_group` to prevent voiding the candidate. This applies when the target deliverable requires a group expansion and the starting stock includes the expanded group output.  

**Applicability:**  
This rule is valid in cases where the supplier or prior steps have already fulfilled the prerequisite for group expansion. For example, if `store_expanded` is listed in `starting_stock`, reapplying `expand_group` with `store` as the group type will trigger an irreversible failure, as observed in trajectory R14.  

**Unresolved Cases:**  
- If the required expanded group output is absent from `starting_stock` and `available_outputs`, `expand_group` may be necessary. However, this scenario is not tested in the provided evidence.  
- The order of operations (e.g., expanding groups like `store_expanded` before mapping) may affect success, but this dependency is not explicitly validated here.  

**Citations:**  
- Trajectory R14: Attempting `expand_group` after the expanded group output was already in `starting_stock` caused a `candidate_void` error, confirming that reapplying single-use steps is invalid.  
- Public task context: Processing is single-use, and applying an operation already performed voids the candidate.  

**Alternative Explanations:**  
- The failure in R14 might also stem from missing prerequisites for `map_lines` or other steps, but the explicit void from `expand_group` is the terminal cause.  
- If the expanded group output were not in `starting_stock`, `expand_group` would be required, but this case is not tested.  

**Conclusion:**  
This skill prioritizes checking for existing outputs before applying processing steps, avoiding conflicts and ensuring efficient use of calls.

## Workflow
1. Check if the required expanded group output (`store_expanded`, `period_expanded`, or `account_expanded`) is present in `starting_stock` or `available_outputs`.
2. If the output is already available, skip calling `expand_group`.
3. If the output is missing, call `[reuse skill: expand-group | when: group expansion needed | provides: expanded group output]` with the appropriate group type (store, period, or account).

## Constraints / Guardrails
- The group must be the outermost remaining group.
- The `expand_group` tool must be used for the specific group type.
- This operation is single-use and voids the candidate if reapplied.

## Output
The expanded group output (e.g., `store_expanded`, `period_expanded`, or `account_expanded`) as required by the deliverable.
