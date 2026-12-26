# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using boolean facts about the order (a-f) to determine the applicable promotion, prioritizing the first true condition. The task class is promotion-eligibility-evaluation.

## Possible Strategies
1. Evaluate conditions in strict order: (b AND e) → (f) → (d)
2. Apply the promotion associated with the first true condition
3. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- **promotion-evaluation-logic**: Provides abstract pattern for evaluating promotions based on ordered conditions
- **promotion-evaluation-abstract-pattern**: High-level pattern for evaluating promotions using ordered conditional logic
- **promotion-evaluation-framework**: Abstract framework for determining promotions based on ordered conditional logic

## Execution Checklist
1. **Check Condition 1**: Is (b AND e) true?
   - b = Membership status is "Member" (true in this case)
   - e = Order includes a store-brand item (true in this case)
   - Result: Condition 1 is true → Apply "Free shipping" (based on logical mapping of store-brand items to shipping promotions)

2. **If Condition 1 is false**, check Condition 2: Is (f) true?
   - f = Order was placed on Saturday or Sunday (true in this case, but Condition 1 already triggered)

3. **If Condition 2 is false**, check Condition 3: Is (d) true?
   - d = Merchandise subtotal ≥ CNY 200 (false in this case, as subtotal is 86)

4. **If all conditions are false**, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order; skipping conditions may lead to incorrect promotions
- Each of the six facts (a-f) must be used exactly once across the three conditions
- The mapping between conditions and promotions must be consistent with the task's four options

Current observations and environment feedback always override this skill.