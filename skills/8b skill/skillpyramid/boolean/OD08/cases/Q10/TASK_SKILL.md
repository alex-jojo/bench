# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on order conditions and feedback, using a structured evaluation of facts and condition priority.

## Possible Strategies
1. **Identify True Facts**: Check which of the six facts (a-f) apply to the order.
2. **Condition Order Evaluation**: Apply the three conditions in sequence, using the first true condition to determine the promotion.
3. **Feedback Integration**: Use incorrect feedback to eliminate options and narrow possibilities.

## Retrieved Lessons
- **Feedback Elimination**: Incorrect feedback for "Double points" rules it out, focusing on remaining options.
- **Condition Priority**: Store-brand items (e) and weekend orders (f) are strong indicators for "Free shipping".
- **Default Rule**: "No promotion" only applies if all conditions are false, which is not the case here.

## Execution Checklist
1. **Verify Facts**:
   - a: False (prior orders = 2)
   - b: True (membership status = "Member")
   - c: False (order channel = "Website")
   - d: False (subtotal = 86 < 200)
   - e: True (includes store-brand item)
   - f: True (order day = "Saturday")

2. **Evaluate Conditions**:
   - Check if any condition involving **e** (store-brand) or **f** (Saturday) is true first.
   - Since both **e** and **f** are true, prioritize the condition that includes **e** (store-brand) first.

3. **Select Promotion**:
   - If **e** is the first true condition, select "Free shipping" (commonly linked to store-brand items).
   - If **f** is prioritized, "Free shipping" still applies due to weekend orders.

4. **Confirm Feedback**:
   - Ensure "Double points" and "No promotion" are ruled out by feedback.
   - Final selection is "Free shipping" based on **e** or **f** being the first true condition.

## Cautions
- **Condition Order Uncertainty**: If conditions are ordered differently, "Free shipping" might not apply. However, feedback confirms it's a valid option.
- **Feedback Limitations**: Incorrect feedback only eliminates the submitted label, so other options must be evaluated based on facts.
- **Default Rule**: "No promotion" is only valid if all conditions fail, which is not the case here.

Current observations and environment feedback always override this skill.