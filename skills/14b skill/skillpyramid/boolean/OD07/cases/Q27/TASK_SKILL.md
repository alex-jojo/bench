# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.

## Possible Strategies
1. Parse order facts into six defined variables (a-f)
2. Evaluate conditions in priority order using fact combinations
3. Apply the first matching promotion label
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- promotion-determination-abstract-pattern: Conditions must use unique fact combinations across three prioritized rules
- promotion-determination-condition-ordering: First matching condition determines promotion, with default only when all conditions fail
- OD-od07-h03: When a, b, e are true but c and d are false, "Double points" is not applicable
- OD-od07-h17: Default promotion may vary between instances, but must be one of the four allowed options

## Execution Checklist
1. Check if condition 1 (a ∧ b ∧ c) is true:
   - a = true (first order)
   - b = true (member)
   - c = false (website)
   - Condition 1 fails

2. Check if condition 2 (d ∧ e) is true:
   - d = false (subtotal < 200)
   - e = true (store-brand item)
   - Condition 2 fails

3. Check if condition 3 (e ∧ f) is true:
   - e = true (store-brand item)
   - f = false (Wednesday)
   - Condition 3 fails

4. Apply default promotion "No promotion" when all conditions fail

## Cautions
- Conditions must be evaluated in strict priority order
- Each fact (a-f) must be used exactly once across conditions
- Default promotion is only applied when all three conditions explicitly fail
- Historical instances show varying default promotions, but this task requires consistent application of the defined structure

Current observations and environment feedback always override this skill.