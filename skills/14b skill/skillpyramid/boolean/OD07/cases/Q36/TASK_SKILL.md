# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.

## Possible Strategies
1. Parse order details into the six boolean facts (a-f)
2. Evaluate conditions in sequence: 
   - Condition 1: a (first order)
   - Condition 2: b ∧ e (member + store-brand item)
   - Condition 3: c ∧ d ∧ f (app + subtotal ≥200 + weekend)
3. Apply the first matching condition's associated promotion
4. If no conditions match, apply default "No promotion"

## Retrieved Lessons
- promotion-determination-abstract-pattern: Conditions must use unique fact combinations and be evaluated in sequence
- promotion-determination-condition-ordering: Condition order determines priority (earlier conditions override later ones)
- OD-od07-h05: When a= false, b= true, e= true, c= true, d= true, f= false, condition 2 (b ∧ e) is true
- OD-od07-h08: Condition f ∧ d maps to "CNY 20 off" when applicable
- OD-od07-h13: b ∧ f (member + weekend) triggers a promotion (not "No promotion")

## Execution Checklist
1. **Check Condition 1**: Is this the customer's first order (a)? 
   - If true → Apply "Double points" (based on inferred mapping)
2. **Check Condition 2**: Is the customer a Member (b) AND does the order include a store-brand item (e)?
   - If true → Apply "CNY 20 off" (based on OD-od07-h05 and OD-od07-h08 patterns)
3. **Check Condition 3**: Was the order placed via app (c), subtotal ≥ CNY200 (d), and on weekend (f)?
   - If true → Apply "Free shipping" (inferred from condition structure)
4. **Default**: If all conditions false → Apply "No promotion"

## Cautions
- Condition order is critical - only the first true condition applies
- Each of the six facts must be used exactly once across the three conditions
- The exact promotion-label mapping relies on inferred patterns from examples
- Default applies only when all three conditions are false
- Environment feedback may override condition assumptions

Current observations and environment feedback always override this skill.