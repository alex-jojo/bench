# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email based on service failures, customer impact, workarounds, deadlines, executive involvement, and explicit urgency requests.

## Possible Strategies
Evaluate the email against six conditions in order (a, b, c, d, e, f). The first true condition determines the priority. If none are true, default to P3.

## Retrieved Lessons
- **MX-mx04-h17**: No workaround (c) leads to P2 if service failure (a) is false and customer is unaffected (b).
- **MX-mx04-h12**: No workaround (c) overrides urgency (f) and executive (e) if deadlines (d) are not stated.
- **MX-mx04-h10**: Service failure (a) directly maps to P0, but customer impact (b) or no workaround (c) may override.
- **MX-mx04-h19**: Default to P1 if none of a, b, c are true, even with executive (e) or urgent (f) requests.
- **MX-mx04-h08**: No workaround (c) explicitly leads to P0.
- **MX-mx04-h02**: Service failure (a) is the highest priority (P0), overriding other factors.

## Execution Checklist
1. **Check for service failure (a)**: Is the email reporting a service failure?  
   - **False** (Service is confirmed to be running normally).

2. **Check for customer impact (b)**: Is the customer's business affected?  
   - **False** (Customer's work is unaffected).

3. **Check for no workaround (c)**: Is there currently no workaround available?  
   - **True** (Email states "There is currently no workaround available for this request").

4. **Check for deadline (d)**: Is there an explicitly stated deadline?  
   - **False** (No delivery date or completion deadline is agreed upon).

5. **Check for executive (e)**: Is the sender an executive?  
   - **False** (Sender is a Project Specialist).

6. **Check for urgent request (f)**: Does the sender explicitly ask for urgent/immediate action?  
   - **False** (Email requests to follow the usual schedule).

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadlines and executive involvement only apply if explicitly stated.
- No workaround (c) is a strong indicator for P2 unless overridden by a higher condition (a, b, or d).
- The default (P3) applies only when none of the conditions (a, b, c) are true, even if other factors (d, e, f) are present.

Current observations and environment feedback always override this skill.