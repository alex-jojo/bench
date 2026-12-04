# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate customer order facts (a-f) to determine the first applicable promotion from a predefined hierarchy, with fallback to "No promotion" if no conditions match.

## Possible Strategies
1. Evaluate three ordered conditions using the six predefined facts (a-f) in sequence.
2. Apply the first matching promotion label based on condition evaluation.
3. Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- promotion-evaluation-abstract-framework: Ordered condition evaluation with promotion hierarchy requires strict sequence checking.
- promotion-evaluation-framework: Conditions must be evaluated in sequence as defined by store rules.
- OD-od05-h07: Fact d (subtotal ≥ CNY 200) alone is insufficient without other required conditions (e.g., membership status, product brands, or order channel).
- OD-od05-h13: When d is true, "CNY 20 off" applies even if other facts are true, but d is false here.
- OD-od05-h14: "Free shipping" requires combination of d and e, both of which are false in this case.

## Execution Checklist
1. **Check condition 1**: Evaluate if it matches the order facts (a-f). This condition might involve combinations like (d AND e) or (b AND c). In this case, all facts except f are false.
2. **Check condition 2**: If condition 1 is false, evaluate the second condition. This might involve (a OR f) or (b AND c). Since a is false and b is false (Regular customer), this condition does not match.
3. **Check condition 3**: If conditions 1 and 2 are false, evaluate the third condition. This might involve (e OR f). While f is true (Saturday), e is false (third-party brands only), so this condition does not match.
4. **Apply default**: If all three conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict sequence as defined by the store's rules.
- Avoid assuming condition order unless explicitly documented.
- Fact overlaps are not allowed; each of the six facts occurs exactly once across the three conditions.
- Default to "No promotion" only when all conditions are false.

Current observations and environment feedback always override this skill.