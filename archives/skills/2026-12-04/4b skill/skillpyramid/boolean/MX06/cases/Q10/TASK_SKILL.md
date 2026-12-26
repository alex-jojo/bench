# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, and urgent requests.

## Possible Strategies
Evaluate the email against conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), and f (urgent request) in order. The first true condition determines the priority. If all three a, b, c are false, use the default (P3).

## Retrieved Lessons
- **MX-mx06-h15**: If the customer's business is affected (b) and no workaround is available (c), the priority is P1.
- **MX-mx06-h12**: Service failure (a) takes precedence over other conditions; if true, priority is P0.
- **MX-mx06-h20**: Workaround availability (c) affects priority; if false, it may lower urgency.

## Execution Checklist
1. **Check a (service failure)**: Is the email reporting a service failure?  
   - **False** (service is running normally).

2. **Check b (customer impact)**: Is the customer's business affected?  
   - **True** (customer's work is blocked).

3. **Check c (no workaround)**: Is no workaround available?  
   - **False** (workaround is available).

4. **Check d (deadline)**: Is a deadline stated?  
   - **False** (no agreed delivery date).

5. **Check e (executive sender)**: Is the sender an executive?  
   - **True** (Chief Operating Officer).

6. **Check f (urgent request)**: Does the sender explicitly ask for urgent action?  
   - **True** ("This is urgent. Please act immediately").

**Priority Determination**:  
- Since **b (customer impact)** is true and **a, c** are false, the priority is **P1**.  
- Executive status (e) and urgent request (f) do not override the first true condition (b).

## Cautions
- Conditions are evaluated in strict order (a → b → c → default).  
- Executive status (e) and urgent request (f) only influence priority if a, b, c are false.  
- Ensure all facts (a, b, c, d, e, f) are correctly mapped to the email content.