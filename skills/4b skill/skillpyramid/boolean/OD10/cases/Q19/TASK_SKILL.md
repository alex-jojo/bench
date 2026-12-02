# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on predefined conditions evaluated in sequence.

## Possible Strategies
Evaluate the three ordered conditions in sequence. If none are met, apply the default. Conditions are structured to use distinct subsets of the six facts (a-f), with each condition containing one or more facts joined by logical operators.

## Retrieved Lessons
- **OD-od10-h03**: If membership status is "Member" (b) and merchandise subtotal ≥ CNY 200 (d), apply "CNY 20 off".
- **OD-od10-h16**: If the order includes a store-brand item (e), has a subtotal ≥ CNY 200 (d), and is placed on Saturday (f), apply "CNY 20 off".
- **OD-od10-h05**: If the order is placed on Saturday (f), apply "Free shipping".

## Execution Checklist
1. **Check Condition 1**: Is the order a first order (a) and placed via app (c)?  
   - If true, apply **"Double points"**.
2. **Check Condition 2**: Is the customer a member (b) and the subtotal ≥ CNY 200 (d)?  
   - If true, apply **"CNY 20 off"**.
3. **Check Condition 3**: Is the order placed on Saturday (f)?  
   - If true, apply **"Free shipping"**.
4. **Default**: If none of the conditions are met, apply **"No promotion"**.

## Cautions
- Conditions are evaluated in strict order. The first true condition determines the promotion.
- Ensure facts are correctly mapped to conditions. If conditions are unclear, prioritize the first true condition.
- The default applies only when all three conditions are false.