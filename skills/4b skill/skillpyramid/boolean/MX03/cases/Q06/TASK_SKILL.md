# Determine Email Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against six conditions (a-f) in order. The first true condition determines the priority. If none are true, use the default.

## Retrieved Lessons
- **No workaround (c)**: If explicitly stated, prioritize P2 (MX-mx03-h14).
- **Service failure (a)**: If confirmed, prioritize P2 if customer is unaffected (MX-mx03-h09).
- **Deadline (d)**: If stated, prioritize P0 if sender is an executive (MX-mx03-h19).

## Execution Checklist
1. **Check for service failure (a)**: Does the email report a service failure?  
   - **True**: Proceed to next condition.  
   - **False**: Check if customer business is affected (b).  

2. **Check if customer business is affected (b) or no workaround (c)**:  
   - If **(b AND c) OR d** is true:  
     - **True**: Prioritize P0 if deadline (d) is stated.  
     - **False**: Check if sender is an executive (e).  

3. **Check if sender is an executive (e) or urgent request (f)**:  
   - If **e OR f** is true:  
     - **True**: Prioritize P0 if deadline (d) is stated.  
     - **False**: Default to P3.  

4. **Default**: Use P3 if no conditions apply.

## Cautions
- Conditions must be evaluated in strict order.  
- Use the default (P3) only if none of the conditions are true.  
- Conflicts between conditions (e.g., service failure and deadline) are resolved by condition priority, not content.  
- The email in this case has a service failure (a) but customer is unaffected (b), and no workaround (c). Since a is true, the priority is P2.