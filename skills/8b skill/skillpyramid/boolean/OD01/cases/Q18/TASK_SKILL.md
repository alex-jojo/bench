# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Promotion Selection: Identify the first true condition among store-brand item (e), subtotal threshold (d), or weekend order (f) to apply the corresponding promotion label.

## Possible Strategies
1. Check if the order includes a store-brand item (e) first.
2. If e is false, check if the subtotal meets the CNY 200 threshold (d).
3. If both e and d are false, confirm if the order was placed on a weekend (f).
4. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- **cny-20-off-condition-check**: Sequentially evaluate e → d → f conditions. Apply "CNY 20 off" for the first true condition.
- **od-od01-h16**: Reuse the condition evaluation skill for store-brand, subtotal, or weekend checks.
- **od-od01-h09**: Prioritize first-time member checks (a and b) but defer to e/d/f conditions when applicable.

## Execution Checklist
1. **Check store-brand item (e)**: The order includes a store-brand item (`product_brands: "Includes a store-brand item"`).  
   - **Result**: Condition e is **true**.
2. **Evaluate subtotal (d)**: The subtotal is 86 CNY (< 200).  
   - **Result**: Condition d is **false**.
3. **Check weekend order (f)**: The order was placed on Wednesday.  
   - **Result**: Condition f is **false**.
4. **Apply promotion**: Since e is true, apply "CNY 20 off" per condition priority.

## Cautions
- Conditions must be evaluated in strict priority order (e → d → f).  
- Ensure the six facts (a, b, c, d, e, f) are used exactly once across conditions.  
- Default to "No promotion" only when all conditions are false.  
- Membership status (b) and app usage (c) are not part of this condition set but may influence other promotions.  

Current observations and environment feedback always override this skill.