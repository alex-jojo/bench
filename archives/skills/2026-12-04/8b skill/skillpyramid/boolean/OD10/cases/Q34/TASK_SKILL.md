# Promotion Selection via Sequential Condition Check

## Purpose
Select the correct promotion by evaluating ordered conditions and applying the first true condition's promotion, or default to "No promotion" if all conditions fail.

## Possible Strategies
1. Check if the first condition (a AND b) is true
2. If not, check the second condition (d)
3. If not, check the third condition (e OR f)
4. If all conditions fail, apply default "No promotion"

## Retrieved Lessons
- Use membership status (b) and order history (a) for promotion eligibility
- Prioritize subtotal threshold (d) as a key condition
- Handle default case when multiple conditions fail

## Execution Checklist
- Check if customer has prior orders (a) and is a member (b): false (a) AND true (b) = false
- Check if subtotal ≥ CNY 200 (d): true (218 ≥ 200)
- Since d is true, apply "CNY 20 off" promotion
- No need to evaluate remaining conditions

## Cautions
- Conditions must be evaluated in exact order
- Verify facts are uniquely assigned across conditions
- Ensure subtotal calculation excludes shipping costs

Current observations and environment feedback always override this skill.