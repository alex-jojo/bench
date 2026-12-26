# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on ordered conditions and a default, using the first true condition to determine the label.

## Possible Strategies
Evaluate conditions in the specified order. The first true condition determines the promotion. If all conditions are false, use the default "No promotion".

## Retrieved Lessons
- **OD-od05-h15**: Membership (b) and subtotal (d) are critical factors. If a condition is true, it triggers a promotion.
- **OD-od05-h02**: Prior orders (a) and membership (b) influence promotions. The first true condition (e.g., a or b) determines the label.
- **OD-od05-h20**: Subtotal (d) and store-brand (e) affect promotions. Feedback rules out "CNY 20 off", narrowing options.
- **OD-od05-h14**: Store-brand (e) and subtotal (d) override defaults. Feedback invalidates "Double points", suggesting other options.

## Execution Checklist
1. **Check Condition a**: Is this the customer's first order?  
   - *False* (prior orders = 2).

2. **Check Condition b**: Is the customer a member?  
   - *True* (membership_status = "Member").

3. **Check Condition c**: Was the order placed through the app?  
   - *False* (order_channel = "Website").

4. **Check Condition d**: Is the subtotal ≥ CNY 200?  
   - *True* (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218).

5. **Check Condition e**: Does the order include a store-brand item?  
   - *False* (product_brands = "Third-party brands only").

6. **Check Condition f**: Was the order placed on Saturday/Sunday?  
   - *False* (order_day = "Wednesday").

7. **Map First True Condition to Promotion**:  
   - **Condition b (Membership)** is true first.  
   - Based on retrieved lessons, **"Double points"** is the likely promotion for membership (b), as "CNY 20 off" is ruled out.

## Cautions
- **Ambiguity in Condition Mapping**: The exact condition-to-label mapping is not fully resolved, but feedback rules out "CNY 20 off".
- **Condition Order Dependency**: If conditions were prioritized differently (e.g., d over b), the promotion might vary.
- **Feedback Limitations**: Incorrect feedback only rules out the submitted label, leaving other options unresolved.

Current observations and environment feedback always override this skill.