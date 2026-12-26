# Promotion Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order facts against three conditions to determine the applicable promotion, defaulting to "No promotion" if all conditions fail.

## Possible Strategies
1. Check if the first condition (e.g., a AND d) is true → "Double points"
2. If not, check the second condition (e.g., e AND d) → "CNY 20 off"
3. If not, check the third condition (e.g., c OR f) → "Free shipping"
4. If all fail, apply "No promotion"

## Retrieved Lessons
- From **OD-od10-h03**: A condition combining **e (store-brand item)** and **d (subtotal ≥ CNY 200)** triggers "CNY 20 off".
- From **OD-od10-h15**: A condition combining **a (first order)** and **d (subtotal ≥ CNY 200)** triggers "Double points".
- From **OD-od10-h10**: If **d (subtotal ≥ CNY 200)** is true but other conditions fail, the default "No promotion" may still apply depending on condition prioritization.

## Execution Checklist
1. **Check condition 1**: Is the customer's first order (a) AND subtotal ≥ CNY 200 (d)?  
   - If true → "Double points"
2. **Check condition 2**: Does the order include a store-brand item (e) AND subtotal ≥ CNY 200 (d)?  
   - If true → "CNY 20 off"
3. **Check condition 3**: Is the order placed via app (c) OR on a weekend (f)?  
   - If true → "Free shipping"
4. **Default**: If all conditions are false → "No promotion"

## Cautions
- Conditions must be evaluated in the specified order; later conditions are only checked if earlier ones are false.
- The exact mapping of facts to conditions is not fully specified, so assumptions must align with task structure.
- The default applies only if **all three conditions** are false, not just one.

Current observations and environment feedback always override this skill.