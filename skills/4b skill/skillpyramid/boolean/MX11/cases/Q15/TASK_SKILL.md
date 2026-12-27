# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on six facts: service failure (a), customer impact (b), no workaround (c), deadline (d), sender role (e), and urgent request (f). The first true condition determines the priority; if none are true, use the default (P3).

## Possible Strategies
1. Check for service failure (a): If true, assign P0.
2. Check for customer impact (b): If true, assign P1.
3. Check for no workaround (c): If true, assign P2.
4. If none of the above, evaluate the default (d, e, f). If any are true, assign P0-P3 based on the most critical factor.

## Retrieved Lessons
- **MX-mx11-h04**: Explicit urgent request (f) directly elevates priority to P0.
- **MX-mx11-h13**: No workaround (c) maps to P1 when no other conditions are true.
- **MX-mx11-h09**: Executive role (e) and deadline (d) together justify P2 when other conditions are false.
- **MX-mx11-h02**: No workaround (c) and executive role (e) both influence priority, but c takes precedence in the order of conditions.

## Execution Checklist
1. **Service Failure (a)**: Is the email reporting a service failure?  
   - **False** (service is running normally).  
2. **Customer Impact (b)**: Is the customer's business affected?  
   - **True** (customer confirmed work is blocked).  
3. **No Workaround (c)**: Is there no workaround available?  
   - **True** (email explicitly states no workaround).  
4. **Deadline (d)**: Is there a stated deadline?  
   - **True** (delivery must be completed by 09:00 on November 10).  
5. **Sender Role (e)**: Is the sender an executive?  
   - **True** (sender is a Chief Operating Officer).  
6. **Urgent Request (f)**: Does the sender explicitly ask for urgent action?  
   - **True** ("This is urgent. Please act immediately...").  

**Priority Determination**:  
- **Condition b (customer impact)** is the first true condition in the ordered check (a → b → c).  
- Since **b** is true, the priority is **P1**.  

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).  
- The default (P3) applies only if all three conditions (a, b, c) are false.  
- Urgent requests (f) and executive roles (e) are part of the default but do not override conditions a, b, or c.  
- If **f** is true but **b** or **c** are also true, the priority is determined by the first true condition in the ordered checks.  
- The email's urgency (f) and executive role (e) do not independently override conditions a, b, or c.