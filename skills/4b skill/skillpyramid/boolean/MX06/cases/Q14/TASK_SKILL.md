# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority of an email (P0-P3) based on service failure, customer impact, workaround availability, deadlines, sender role, and urgency.

## Possible Strategies
Evaluate conditions in order: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request). Use the first true condition; default is P3.

## Retrieved Lessons
- **MX-mx06-h14**: Service failure (a) takes precedence over other factors.
- **MX-mx06-h10**: Urgent request (f) and deadline (d) override service failure (a) when both are true.
- **MX-mx06-h12**: Service failure (a) is the highest priority, even if a deadline (d) is mentioned.
- **MX-mx06-h20**: Customer impact (b) and no workaround (c) determine P1 if service failure (a) is false.
- **MX-mx06-h04**: Deadlines (d) and urgent requests (f) override customer impact (b) when both are true.

## Execution Checklist
1. **Check service failure (a)**: Is the internal service running normally?  
   - **False** (service is running normally).  
2. **Check customer impact (b)**: Is the customer's business affected?  
   - **True** (customer's work is blocked).  
3. **Check no workaround (c)**: Is there no available workaround?  
   - **True** (no workaround available).  
4. **Check deadline (d)**: Is there a stated deadline?  
   - **False** (no deadline mentioned).  
5. **Check executive sender (e)**: Is the sender an executive?  
   - **False** (sender is a Project Specialist).  
6. **Check urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - **True** ("This is urgent. Please act immediately.").  

**Priority Determination**:  
- **a (service failure)** is false.  
- **b (customer impact)** is true → **P1**.  
- **c (no workaround)** is true, but **b** is evaluated first.  
- **d (deadline)**, **e (executive)**, and **f (urgent request)** are not checked after **b** is true.  

**Final Priority**: **P1** (Customer's business is affected and no workaround is available).  

## Cautions
- Always evaluate conditions in strict order (a → b → c → d → e → f).  
- If **a** is true, it overrides all other conditions.  
- **f (urgent request)** and **d (deadline)** only override **a** if **a** is false.  
- **b (customer impact)** and **c (no workaround)** are only considered if **a** is false.  
- The default (P3) is used only if all three conditions (a, b, c) are false.