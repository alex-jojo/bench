# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions evaluated in sequence, with the first true condition determining the promotion.

## Possible Strategies
1. Check if the order is a first-time purchase (a). If true, apply "Double points".
2. Verify if the order includes a store-brand item (e). If true, apply "Free shipping".
3. Confirm if the order was placed on a weekend (f). If true, apply "CNY 20 off".
4. If none of the above, default to "No promotion".

## Retrieved Lessons
- **OD-od07-h14**: Store-brand items (e) and weekend orders (f) trigger "Free shipping".
- **OD-od07-h09**: Weekend orders (f) associate with "CNY 20 off".
- **OD-od07-h02**: Subtotal ≥ CNY 200 (d) maps to "CNY 20 off".
- **OD-od07-h10**: First-time orders (a) apply "Double points".

## Execution Checklist
1. **Check first-time order (a)**: If true, promote "Double points".
2. **Check store-brand item (e)**: If true, promote "Free shipping".
3. **Check weekend order (f)**: If true, promote "CNY 20 off".
4. **Default**: If none apply, select "No promotion".

## Cautions
- Conflicting mappings between conditions and labels exist; prioritize the first true condition in the ordered sequence.
- Feedback rules out "Double points" for this instance, so evaluate subsequent conditions.
- Ensure conditions are evaluated in the order: a → e → f.

Current observations and environment feedback always override this skill.