# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions using a prioritized evaluation of facts.

## Possible Strategies
1. Evaluate conditions in the order: 
   - **Condition 1**: (b AND d) → "Double points" 
   - **Condition 2**: (d) → "CNY 20 off" 
   - **Condition 3**: (e OR f) → "Free shipping"
2. If all conditions are false, default to "No promotion".
3. Prioritize store-brand items (e) as they consistently map to "Free shipping" in multiple observations.

## Retrieved Lessons
- When a member (b) and subtotal ≥200 (d) are true, the promotion is likely "Double points" or "Free shipping" depending on condition priority.
- Store-brand items (e) consistently qualify for "Free shipping".
- Subtotal ≥200 (d) alone may trigger "CNY 20 off" but this was ruled out in some observations.
- First-time orders (a) with membership (b) suggest "Double points" but this was invalidated in some cases.

## Execution Checklist
- **Check Condition 1**: Is the customer a member (b) and subtotal ≥200 (d)? → "Double points"
- **If not**, **Check Condition 2**: Is the subtotal ≥200 (d)? → "CNY 20 off"
- **If not**, **Check Condition 3**: Does the order include a store-brand item (e) or was it placed on a weekend (f)? → "Free shipping"
- **If none are true**, default to "No promotion"

Current observations and environment feedback always override this skill.