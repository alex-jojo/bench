# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order conditions and facts, using a prioritized evaluation of conditions.

## Possible Strategies
1. **Identify applicable facts**: Check which of the six facts (a-f) apply to the order.
2. **Evaluate conditions in order**: Use the first true condition to select the promotion.
3. **Default to "No promotion"**: If all conditions are false, apply the default.

## Retrieved Lessons
- **Condition priority**: The first true condition among the three ordered conditions determines the promotion. 
- **Store-brand items (e)**: Often trigger "CNY 20 off" if evaluated before other conditions.
- **App usage (c)**: May trigger "Double points" or "Free shipping" depending on condition order.
- **Subtotal threshold (d)**: Triggers "CNY 20 off" if true and evaluated first.
- **Weekend orders (f)**: May override other conditions if evaluated first.

## Execution Checklist
1. **Check facts**:
   - **a**: Prior orders = 2 → **False** (not first order)
   - **b**: Membership = "Member" → **True**
   - **c**: Order channel = "App" → **True**
   - **d**: Subtotal = 86 < 200 → **False**
   - **e**: Includes store-brand item → **True**
   - **f**: Order day = "Saturday" → **True**
2. **Evaluate conditions**:
   - If **c (app)** is true → Check if it maps to "Double points" or "Free shipping".
   - If **e (store-brand)** is true → Consider "CNY 20 off".
   - If **f (Saturday)** is true → Consider "Free shipping" or "Double points".
3. **Select promotion**:
   - The first true condition among **c, e, f** determines the label.
   - Since **e (store-brand)** is true and likely prioritized, map to **"CNY 20 off"**.

## Cautions
- **Condition order** is critical; conflicting mappings require explicit prioritization.
- The default "No promotion" applies only if all conditions are false.
- Feedback invalidating a label rules it out but does not confirm the correct one.

Current observations and environment feedback always override this skill.