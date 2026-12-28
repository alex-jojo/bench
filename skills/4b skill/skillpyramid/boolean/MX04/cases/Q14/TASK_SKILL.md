# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the urgency priority (P0-P3) of an email based on predefined conditions related to service failure, customer impact, workaround availability, deadlines, executive sender, and urgent requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition dictates the priority. If none apply, default to P3.

## Retrieved Lessons
- **MX-mx04-h19**: Urgency and executive sender can override other conditions, but the default (P1) applies when a, b, c are false.
- **MX-mx04-h10**: Service failure (a) and customer impact (b) are critical for P0, but the absence of a deadline (d) or urgency (f) may reduce priority.
- **MX-mx04-h07**: No workaround (c) independently triggers P0.
- **MX-mx04-h12**: Deadline (d) and urgency (f) can elevate priority, but no workaround (c) takes precedence.
- **MX-mx04-h08**: Explicit no workaround (c) directly triggers P0.
- **MX-mx04-h17**: Service failure (a) is strong, but customer impact (b) and deadlines (d) override it if not confirmed.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - **False** (Service is running normally).  
2. **Check for customer impact (b)**: Is the customer's business affected?  
   - **True** (Customer's work is blocked).  
3. **Check for no workaround (c)**: Is there no workaround available?  
   - **True** (No workaround is available).  
4. **Check for deadline (d)**: Is a deadline stated?  
   - **False** (No deadline mentioned).  
5. **Check for executive sender (e)**: Is the sender an executive?  
   - **False** (Sender is a Project Specialist).  
6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent action?  
   - **True** ("This is urgent. Please act immediately...").  

**Priority Determination**:  
- Condition **b** (customer impact) is the first true condition, so the priority is **P1**.  
- Despite **c** (no workaround) and **f** (urgent request) being true, **b** takes precedence in the ordered evaluation.  

## Cautions
- Conditions are evaluated in strict order (a > b > c > d > e > f).  
- The default (P3) applies only if none of the conditions are met.  
- The sender's role (e) and urgency (f) do not override **b** or **c** in this case.  
- Always prioritize **P0** if **c** is explicitly confirmed, regardless of other factors.  
- Current observations and environment feedback always override this skill.