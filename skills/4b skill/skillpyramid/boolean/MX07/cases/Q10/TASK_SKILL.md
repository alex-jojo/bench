# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If none of a, b, c are true, evaluate the sender's role (e) and urgency (f) to determine the priority.

## Retrieved Lessons
- **Customer impact (b)** directly determines P1 when true (MX-mx07-h05).
- **Executive sender (e)** and **urgent request (f)** take precedence over other conditions if they are true (MX-mx07-h08).
- **Service failure (a)** overrides all other factors and assigns P0 (MX-mx07-h20).

## Execution Checklist
1. **Check service failure (a):** Is the internal processing service reported as failing?  
   - In this email: **False** (service is running normally).
2. **Check customer impact (b):** Is the customer's business blocked?  
   - In this email: **True** (customer confirmed work is blocked).
3. **Check workaround availability (c):** Is a workaround explicitly available?  
   - In this email: **False** (a workaround is available).
4. **Check deadline (d):** Is a deadline explicitly stated?  
   - In this email: **False** (no agreed delivery date).
5. **Check sender role (e):** Is the sender an executive?  
   - In this email: **True** (Chief Operating Officer).
6. **Check urgency (f):** Is there an explicit request for immediate action?  
   - In this email: **True** ("This is urgent. Please act immediately").

## Cautions
- Conditions (a, b, c) are evaluated in strict order. If any is true, it overrides other factors.
- Executive status (e) and urgency (f) only influence the priority if none of a, b, c are true.
- The default (P3) is used only when all three conditions (a, b, c) are false and no other factors apply.
- Always prioritize the first true condition in the ordered list (a → b → c).

Current observations and environment feedback always override this skill.