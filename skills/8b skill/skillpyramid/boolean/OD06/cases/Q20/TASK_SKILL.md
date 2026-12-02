# Promotion Selection Based on Ordered Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on ordered conditions using shared evaluation logic. This skill applies the default promotion when all conditions are false.

## Possible Strategies
Evaluate the three ordered conditions sequentially using the shared condition evaluation logic. The first true condition determines the promotion. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- Use condition-evaluation-logic to check facts a, b, c, d, e, f in sequence
- Apply "Free shipping" when app-based (c) and store-brand (e) conditions are met
- Use "Double points" for new members (a) and membership (b) conditions
- Default to "No promotion" when all conditions fail

## Execution Checklist
1. Check if condition 1 is true: (a AND b AND c) OR (d AND e) OR f
   - a = false (prior orders = 2)
   - b = false (membership status = "Regular customer")
   - c = true (order channel = "App")
   - d = false (subtotal = 86 < 200)
   - e = false (third-party brands only)
   - f = false (order day = "Wednesday")
   - Condition 1 evaluates to false

2. Check if condition 2 is true: (a AND b) OR (d AND e) OR f
   - All components false
   - Condition 2 evaluates to false

3. Check if condition 3 is true: (a AND c) OR (d AND e) OR f
   - All components false
   - Condition 3 evaluates to false

4. Since all conditions are false, apply default promotion "No promotion"

## Cautions
- Conditions must be evaluated in strict order
- Default applies only when all conditions are false
- Store-brand status is critical for shipping promotions
- Membership status affects double points eligibility
- Verify all six facts are used exactly once across conditions
Current observations and environment feedback always override this skill.