# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify an email's priority (P0-P3) based on service failure, customer impact, workarounds, deadlines, sender role, and urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If none of a-c are true, evaluate deadlines (d), sender role (e), or urgent request (f). Use the first true condition or default to P3.

## Retrieved Lessons
- **MX-mx06-h12**: Service failure (a) overrides other conditions. If a is true, priority is P0.
- **MX-mx06-h10**: Explicit urgent request (f) and deadline (d) override service failure. If f is true, priority is P0.
- **MX-mx06-h15**: Customer impact (b) and no workaround (c) together assign P1.
- **MX-mx06-h06**: Executive sender (e) with no urgent request (f) and no deadline (d) assigns P2.

## Execution Checklist
1. **Service Failure (a)**: Is the email reporting a service failure?  
   - This email: **False** (service is running normally).
2. **Customer Impact (b)**: Is the customer's business affected?  
   - This email: **False** (customer's work is unaffected).
3. **No Workaround (c)**: Is no workaround available?  
   - This email: **False** (workaround is available).
4. **Deadline (d)**: Is a deadline stated?  
   - This email: **False** (no agreed deadline).
5. **Sender is Executive (e)**: Is the sender an executive?  
   - This email: **False** (sender is a Project Specialist).
6. **Urgent Request (f)**: Does the sender explicitly ask for urgent action?  
   - This email: **True** ("This is urgent. Please act immediately...").

## Cautions
- **Order Matters**: Evaluate conditions in strict sequence (a → b → c → d → e → f). 
- **Urgent Request (f)** overrides all other conditions if true.
- **Environment Feedback**: Always prioritize feedback over logic when applicable.
- **Ambiguity**: If multiple conditions are true, use the first true condition in the order.