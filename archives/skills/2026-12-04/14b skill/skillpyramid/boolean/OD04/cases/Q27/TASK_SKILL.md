# Promotion Logic Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order using six predefined facts (a-f) and three ordered conditions, applying the first matching promotion or default.

## Possible Strategies
1. Check if the customer is a first-time order (a) and member (b) → "Double points" (based on OD-od04-h11)
2. If not, check if the subtotal meets CNY 200 (d) → "Free shipping" (OD-od04-h07)
3. If not, check for store-brand items (e) or weekend orders (f) → "CNY 20 off" or other promotions
4. If none apply, default to "No promotion" (OD-od04-h18)

## Retrieved Lessons
- **OD-od04-h11** confirms that a (first order) and b (member) together trigger "Double points" when evaluated first.
- **OD-od04-h18** establishes that "No promotion" is the fallback when all conditions fail.
- **OD-od04-h07** indicates that subtotal ≥ CNY 200 (d) maps to "Free shipping" if evaluated before other conditions.

## Execution Checklist
1. **Check condition 1**: Is the customer a first-time order (a = true) and a member (b = true)?
   - If yes → Apply **"Double points"**
2. **Else check condition 2**: Is the merchandise subtotal ≥ CNY 200 (d = true)?
   - If yes → Apply **"Free shipping"**
3. **Else check condition 3**: Does the order include a store-brand item (e = true) or weekend order (f = true)?
   - If yes → Apply **"CNY 20 off"**
4. **Else**: Apply **"No promotion"** as default

## Cautions
- The exact condition order is critical; "Double points" may override other promotions if evaluated first.
- Ensure all six facts (a-f) are used exactly once across conditions.
- The current order's subtotal (CNY 86) excludes "Free shipping" (d = false) and weekend (f = false) triggers.
- Membership status (b = true) and first-time order (a = true) strongly suggest "Double points" unless overridden by earlier conditions.

Current observations and environment feedback always override this skill.