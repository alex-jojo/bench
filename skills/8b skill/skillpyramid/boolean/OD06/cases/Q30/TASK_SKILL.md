# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from the given options based on the order's conditions and their evaluation priority.

## Possible Strategies
1. Identify which of the six facts (a-f) are true for the current order.
2. Evaluate the three ordered conditions in sequence, using the first true condition to determine the promotion.
3. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **Store-brand items (e)** and **weekend orders (f)** are strong indicators for **Free shipping**.
- **Member status (b)** combined with **subtotal ≥200 (d)** typically maps to **Double points** or **Free shipping**, depending on condition priority.
- **App orders (c)** with **subtotal ≥200 (d)** often trigger **CNY 20 off**.
- **First-time orders (a)** may qualify for **Double points** if evaluated before other conditions.

## Execution Checklist
1. **Check true facts**: 
   - `b` (Member) = true
   - `c` (App) = true
   - `e` (Store-brand) = true
   - `f` (Saturday) = true
2. **Evaluate conditions in order**:
   - If **(e OR f)** is the first condition, select **Free shipping**.
   - If **(b AND d)** is the first condition, select **Double points**.
   - If **(c AND d)** is the first condition, select **CNY 20 off**.
3. **Default**: If all conditions are false, select **No promotion**.

## Cautions
- **Condition order is critical**: Feedback invalidates "No promotion" but does not confirm the exact condition priority.
- **Ambiguity in mappings**: Store-brand items (e) and weekend orders (f) may map to "Free shipping," but this depends on unobserved condition logic.
- **Prioritize early conditions**: If (e OR f) is evaluated before (b AND d) or (c AND d), "Free shipping" overrides other promotions.

Current observations and environment feedback always override this skill.