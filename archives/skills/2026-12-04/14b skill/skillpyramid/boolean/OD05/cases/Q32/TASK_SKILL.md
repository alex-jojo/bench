# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion (Double points, CNY 20 off, Free shipping, or No promotion) by evaluating three ordered conditions based on customer order facts (a-f), with fallback to "No promotion" if no conditions match.

## Possible Strategies
Evaluate conditions in sequence using the order facts. Apply the first matching promotion or default to "No promotion" if all conditions are false. Conditions are combinations of the six facts (a-f), each used exactly once across the three conditions.

## Retrieved Lessons
- **promotion-evaluation-abstract-framework**: Conditions must be evaluated in sequence as defined by the store's rules.
- **OD-od05-h17**: When the merchandise subtotal (d) is ≥ CNY 200, "Free shipping" is applied, even if other conditions are true.
- **OD-od05-h07**: Fact d (subtotal ≥ 200) alone is insufficient if other required conditions (e.g., membership, product brands, or order channel) are not met.
- **OD-od05-h13**: The order of conditions is critical. If d is the first condition evaluated, it overrides other true facts.

## Execution Checklist
1. **Check condition 1**: Likely involves d (subtotal ≥ CNY 200). If true, apply "Free shipping".
2. **Check condition 2**: If d is false, check for combinations like (f AND e) or (b AND c). In this case, f is true but e is false, so condition 2 would be false.
3. **Check condition 3**: If conditions 1 and 2 are false, check for (a OR f). Here, a is false but f is true, so condition 3 is true. However, the promotion for this condition is unclear from the data.
4. **Apply default**: If all conditions are false, apply "No promotion".

## Cautions
- The exact order of conditions is critical but not explicitly provided. Assume d is the first condition based on retrieved skill OD-od05-h17.
- Avoid assuming condition mappings unless explicitly documented. For example, "Double points" might be linked to (a AND b), but this is not confirmed.
- Default to "No promotion" only if all three conditions are false, which is not the case here since d is true.

Current observations and environment feedback always override this skill.