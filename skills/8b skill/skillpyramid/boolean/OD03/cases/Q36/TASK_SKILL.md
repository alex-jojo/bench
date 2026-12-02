# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition among ordered conditions or the default.

## Possible Strategies
1. Evaluate conditions in sequence: **d (subtotal ≥ CNY 200)**, **e (store-brand item)**, and **c (order via app)**.
2. Prioritize **d** as the primary trigger for "CNY 20 off" when true.
3. Use the default "No promotion" only if all conditions are false.

## Retrieved Lessons
- **Condition d (subtotal ≥ CNY 200)**: Triggers "CNY 20 off" when first true (OD-od03-h20). 
- **Condition e (store-brand item)**: May align with "CNY 20 off" but is secondary to d (OD-od03-h13). 
- **Condition c (app)**: Not directly tied to a specific promotion in this instance. 

## Execution Checklist
- **Check condition d**: Subtotal is CNY 218 (≥200) → **true**.
- **Check condition e**: Includes store-brand item → **true**.
- **Check condition c**: Order via app → **true**.
- **First true condition**: d (subtotal ≥200) overrides e and c.
- **Map to promotion**: "CNY 20 off" (confirmed by OD-od03-h20).

## Cautions
- Conflicting promotions (e.g., "Free shipping") may exist for the same condition in different instances.
- Ensure conditions are evaluated in the correct order (d > e > c).
- "No promotion" is invalid here due to feedback ruling it out.

Current observations and environment feedback always override this skill.