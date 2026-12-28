# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failure, customer impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If service failure is false, check if customer's business is affected (b). If true, assign P0.
3. If both a and b are false, check for no workaround (c). If true, assign P2.
4. If c is false, check for a deadline (d). If true, assign P0.
5. If d is false, check if sender is an executive (e). If true, assign P0.
6. If e is false, check if sender explicitly asks for urgent action (f). If true, assign P0.
7. If none of the above, assign P3.

## Retrieved Lessons
- **MX-mx02-h20**: Urgent request (f) triggers P0 if any of the three conditions (a, b, c) are false.
- **MX-mx02-h10**: Deadline (d) triggers P0 if no higher-priority conditions are met.
- **MX-mx02-h08**: Customer impact (b) overrides service failure (a) if true.

## Execution Checklist
- **Check a (service failure)**: Is the email reporting a service failure?  
  - **False** (Service is running normally).
- **Check b (customer's business affected)**: Is the customer's work blocked?  
  - **True** (Customer cannot proceed).
- **Check c (no workaround)**: Is there no workaround available?  
  - **True** (No workaround provided).
- **Check d (deadline)**: Is there a stated deadline?  
  - **True** (Delivery must be completed by 09:00 on November 10).
- **Check e (executive)**: Is the sender an executive?  
  - **True** (Chief Operating Officer).
- **Check f (urgent request)**: Does the sender explicitly ask for urgent action?  
  - **True** ("This is urgent. Please act immediately.").

## Cautions
- Conditions are evaluated in strict order: a → b → c → d → e → f.
- Urgent requests (f) only override other conditions if a, b, c are false.
- Deadlines (d) and executive status (e) are only relevant if a, b, c are false.
- The presence of multiple true conditions (e.g., b, d, f) does not change the priority determined by the first true condition.
- Always prioritize the first true condition in the order of a, b, c, d, e, f.