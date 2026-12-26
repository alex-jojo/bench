# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the evaluated conditions in order of priority.

## Possible Strategies
1. Evaluate conditions in the specified order: (a AND b), (e OR f), (c OR d)
2. Apply the first true condition to select the promotion
3. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- If the customer's first order (a) and membership status (b) are both true, "Double points" applies
- Store-brand items (e) and weekend orders (f) influence promotion selection
- Subtotal ≥ CNY 200 (d) and app orders (c) are critical for other promotions
- The default "No promotion" applies when all conditions are false

## Execution Checklist
1. Check if (a AND b) is true: 
   - If true, select "Double points"
2. If not, check if (e OR f) is true: 
   - If true, select "Free shipping"
3. If not, check if (c OR d) is true: 
   - If true, select "CNY 20 off"
4. If all conditions are false, default to "No promotion"

## Cautions
- Conditions must be evaluated in strict order
- Prioritize "Double points" for first orders and members
- Ensure subtotal and channel checks align with condition requirements
- Feedback rules out only the submitted label, so adapt based on new information

Current observations and environment feedback always override this skill.