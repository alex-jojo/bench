# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on predefined conditions related to service failure, customer impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
1. Check for service failure (a). If true, assign P0.
2. If a is false, check if the customer's business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If c is false, evaluate the remaining conditions (d, e, f) in order. If none apply, assign P3.

## Retrieved Lessons
- **MX-mx11-h08**: No workaround (c) maps to P2.
- **MX-mx11-h02**: No workaround (c) maps to P2.
- **MX-mx11-h09**: Deadline (d) and urgent request (f) together map to P2.
- **MX-mx11-h13**: Urgent request (f) overrides no workaround (c) when applicable.

## Execution Checklist
1. **Service Failure (a)**: Is the email reporting a service failure?  
   - **False** (service is running normally).

2. **Customer Impact (b)**: Is the customer's business affected?  
   - **True** (customer's work is blocked and cannot proceed).

3. **No Workaround (c)**: Is no workaround available?  
   - **False** (a workaround is available).

4. **Deadline (d)**: Is there a stated deadline?  
   - **False** (no deadline mentioned).

5. **Executive Sender (e)**: Is the sender an executive?  
   - **False** (sender is a Project Specialist).

6. **Urgent Request (f)**: Does the sender explicitly ask for urgent action?  
   - **False** (sender requests to follow the usual schedule).

## Cautions
- Conditions must be evaluated in strict order: a → b → c → d → e → f.
- The default (P3) applies only if a, b, and c are all false.
- Urgent requests (f) only override if no workaround (c) is present.
- The sender's role (e) and deadlines (d) are secondary factors unless overriding conditions are met.