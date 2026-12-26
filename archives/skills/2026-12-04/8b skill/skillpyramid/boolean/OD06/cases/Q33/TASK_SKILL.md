# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on ordered conditions using shared evaluation logic. This skill applies the default promotion when all conditions are false.

## Possible Strategies
Evaluate the three ordered conditions sequentially using the order data facts. The first true condition determines the promotion. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- Use ordered condition evaluation for promotion selection (od-od06-h03)
- Apply "Double points" for subtotal thresholds (od-od06-h15)
- Use "Free shipping" for store-brand items (od-od06-h03)
- Default to "No promotion" when all conditions fail (od-od06-h06)

## Execution Checklist
1. Check order facts: 
   - a=false (prior orders=2)
   - b=false (membership status=Regular customer)
   - c=false (order channel=Website)
   - d=true (subtotal=218 ≥ CNY 200)
   - e=false (product brands=Third-party only)
   - f=false (order day=Wednesday)

2. Evaluate conditions in sequence:
   - First condition: (a AND b AND c) OR (d AND e) OR f → false
   - Second condition: (a AND b) OR (d AND e) OR f → false
   - Third condition: (a AND c) OR (d AND e) OR f → false

3. Since all conditions are false, apply default promotion "No promotion"

## Cautions
- Conditions must follow the exact order defined in the workflow
- All six facts must be used exactly once across conditions
- Default promotion is only used when all conditions are false
- Condition syntax must use the specified facts with AND/OR operators

Current observations and environment feedback always override this skill.