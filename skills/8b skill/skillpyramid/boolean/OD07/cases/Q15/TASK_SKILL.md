# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions evaluated in sequence, applying the first true condition's promotion.

## Possible Strategies
1. Evaluate conditions in the specified order.
2. Apply the promotion associated with the first true condition.
3. Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- **OD-od07-h14**: If the order includes a store-brand item (e) or was placed on Saturday (f), the promotion is **Free shipping**.
- **OD-od07-h09**: Orders placed on Saturday (f) are associated with **CNY 20 off**.
- **OD-od07-h19**: Saturday orders (f) trigger **Free shipping**.
- **OD-od07-h02**: Subtotal ≥ CNY 200 (d) maps to **CNY 20 off**.
- **OD-od07-h10**: First orders (a) map to **Double points**.

## Execution Checklist
1. **Check if the order includes a store-brand item (e) or was placed on Saturday (f)**:
   - If true, apply **Free shipping**.
2. **If the above is false, check if the subtotal ≥ CNY 200 (d)**:
   - If true, apply **CNY 20 off**.
3. **If the above is false, check if it's a first order (a)**:
   - If true, apply **Double points**.
4. **If all conditions fail, apply "No promotion"**.

## Cautions
- Condition order is critical; conflicting mappings require prioritizing the first true condition.
- Feedback rules out "Double points" in this instance, so focus on conditions involving d (subtotal) or f (Saturday).
- The exact condition order is inferred from feedback, but the promotion for "Free shipping" aligns with both e and f being true.

Current observations and environment feedback always override this skill.