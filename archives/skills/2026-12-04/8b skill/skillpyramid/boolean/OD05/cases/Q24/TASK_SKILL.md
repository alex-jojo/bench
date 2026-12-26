# Promotion Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition from a set of ordered criteria or the default option.

## Possible Strategies
1. **Check Membership Status (b):** If the customer is a member, prioritize this condition.
2. **Evaluate Weekend Orders (f):** If the order was placed on Saturday/Sunday, consider this condition.
3. **Verify App-Based Orders (c):** If the order was placed via the app, apply relevant promotions.
4. **Subtotal Threshold (d):** If the subtotal meets or exceeds CNY 200, apply applicable discounts.
5. **Store-Brand Items (e):** If the order includes store-brand items, trigger specific promotions.
6. **Default to No Promotion:** If none of the conditions are met, apply the default.

## Retrieved Lessons
- **OD-od05-h15:** Prioritize conditions in the order of a (first order), b (membership), c (app), d (subtotal), e (store-brand), f (weekend). The first true condition determines the promotion.
- **OD-od05-h02:** If no prior orders (a) is true, "Double points" is the default promotion. However, in this case, a is false.
- **OD-od05-h20:** If the order is placed via the app (c) or on a weekend (f), consider "Free shipping" or "CNY 20 off" as potential promotions.
- **OD-od05-h14:** If the subtotal meets the threshold (d) or includes store-brand items (e), "CNY 20 off" or "Free shipping" may apply.
- **OD-od05-h04:** If the order is placed on a weekend (f), the promotion could be "Free shipping" or "No promotion," depending on condition mapping.

## Execution Checklist
1. **Check Membership Status (b):** Confirm if the customer is a member.  
   - **If true:** Apply "Double points" (assuming b is the first true condition).  
   - **If false:** Proceed to next condition.  
2. **Evaluate Weekend Orders (f):** Confirm if the order was placed on Saturday/Sunday.  
   - **If true:** Consider "Free shipping" or "No promotion" based on condition mapping.  
   - **If false:** Proceed to next condition.  
3. **Verify App-Based Orders (c):** Confirm if the order was placed via the app.  
   - **If true:** Apply "Double points" (if c is the first true condition).  
   - **If false:** Proceed to next condition.  
4. **Subtotal Threshold (d):** Check if the subtotal meets or exceeds CNY 200.  
   - **If true:** Apply "CNY 20 off" or "Free shipping" based on condition priority.  
   - **If false:** Proceed to next condition.  
5. **Store-Brand Items (e):** Confirm if the order includes store-brand items.  
   - **If true:** Apply "CNY 20 off" or "Free shipping" based on condition priority.  
   - **If false:** Proceed to default.  
6. **Default to No Promotion:** If all conditions are false, apply "No promotion."

## Cautions
- **Ambiguity in Condition Mapping:** Feedback only rules out submitted labels, so the correct promotion remains uncertain without explicit condition-label mappings.  
- **Condition Order Dependency:** The promotion depends on the sequence of conditions. Ensure the correct order is followed.  
- **Feedback Limitations:** Incorrect feedback (e.g., "CNY 20 off" is invalid) rules out only the submitted label, leaving other options unresolved.  

Current observations and environment feedback always override this skill.