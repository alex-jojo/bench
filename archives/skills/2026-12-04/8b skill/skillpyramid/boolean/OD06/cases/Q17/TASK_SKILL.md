# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on ordered conditions using shared evaluation logic. This skill applies the default promotion when all conditions are false.

## Possible Strategies
Evaluate conditions in sequence using the shared condition evaluation logic. If the first true condition is met, apply the corresponding promotion. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **od-od06-h20**: Apply "Free shipping" when app-based (c) and store-brand item (e) conditions are met.
- **od-od06-h15**: Prioritize conditions using shared evaluation logic, with store-brand item (e) as the first priority.
- **od-od06-h09**: Use condition priority for promotion selection, ensuring all six facts (a, b, c, d, e, f) are uniquely mapped across conditions.

## Execution Checklist
1. **Check Condition 1**: Is the order app-based (c) AND includes a store-brand item (e)?  
   - If **true**, apply "Free shipping".
2. **Check Condition 2**: Is the merchandise subtotal ≥ CNY 200 (d)?  
   - If **true**, apply "Double points".
3. **Check Condition 3**: Was the order placed on Saturday/Sunday (f)?  
   - If **true**, apply "Double points".
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the exact order: (c AND e) → d → f.
- Verify that all six facts (a, b, c, d, e, f) are uniquely mapped across conditions.
- Avoid assuming condition syntax not explicitly defined in the task structure.

Current observations and environment feedback always override this skill.