# Promotion Determination via Ordered Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three prioritized conditions using six factual observations (a-f) to determine the applicable promotion, defaulting to a fallback if no conditions match.

## Possible Strategies
1. Check if condition 1 (a: first order) is true. If so, apply "Double points".
2. If condition 1 fails, check condition 2 (b AND e: member + store-brand item). If true, apply "CNY 20 off".
3. If condition 2 fails, check condition 3 (c AND d AND f: app + subtotal ≥200 + weekend). If true, apply "Free shipping".
4. If all conditions fail, apply default "No promotion".

## Retrieved Lessons
- From **promotion-determination-abstract-pattern**: Conditions must be evaluated in sequence, with earlier conditions overriding later ones.
- From **promotion-determination-condition-ordering**: Conditions are likely prioritized as (a), (b AND e), (c AND d AND f).
- From **OD-od07-h05**: When a is true, the first condition triggers "Double points".
- From **OD-od07-h17**: If all conditions fail, the default is "CNY 20 off", but this case has a true condition.

## Execution Checklist
1. **Check condition 1**: Is the order the customer's first (a = true)?  
   - Yes → Apply "Double points".
   - No → Proceed to condition 2.

2. **Check condition 2**: Is the customer a "Member" (b = true) AND the order includes a store-brand item (e = true)?  
   - Yes → Apply "CNY 20 off".
   - No → Proceed to condition 3.

3. **Check condition 3**: Was the order placed via app (c = true), subtotal ≥ CNY 200 (d = true), and on a weekend (f = true)?  
   - Yes → Apply "Free shipping".
   - No → Apply default "No promotion".

## Cautions
- The exact mapping of conditions to promotions is inferred from examples. If environment feedback contradicts this, adjust condition-promotion mappings.
- Ensure each of the six facts (a-f) is used exactly once across the three conditions.
- The default promotion ("No promotion") applies only when all three conditions fail.

Current observations and environment feedback always override this skill.