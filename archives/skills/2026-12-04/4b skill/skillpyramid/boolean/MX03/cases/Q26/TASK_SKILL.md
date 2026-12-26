# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service status, customer impact, workaround availability, deadlines, sender role, and explicit urgency.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Check if the customer's business is affected (b). If true, assign P0.
3. Check if no workaround is available (c). If true, assign P1.
4. Check if a deadline is stated (d). If true, assign P0.
5. Check if the sender is an executive (e). If true, assign P0.
6. Check if urgent action is explicitly requested (f). If true, assign P0.
7. If none of the above conditions are met, assign P3.

## Retrieved Lessons
- **MX-mx03-h04**: No workaround (c) → P1. This applies when a workaround is unavailable.
- **MX-mx03-h16**: Service failure (a) → P0. This overrides other factors like deadlines or executive involvement.
- **MX-mx03-h20**: Urgent request (f) + service failure (a) → P0. Urgent requests (f) are prioritized if not already covered by a, b, or c.
- **MX-mx03-h01**: Executive role (e) → P1 if no other high-priority conditions are met.

## Execution Checklist
- **Check a (service failure)**: Is the email reporting a service failure?  
  - **False** (service is running normally).
- **Check b (customer affected)**: Is the customer's business impacted?  
  - **False** (customer confirmed unaffected).
- **Check c (no workaround)**: Is a workaround unavailable?  
  - **False** (workaround is available).
- **Check d (deadline)**: Is a deadline stated?  
  - **False** (no delivery date or completion deadline).
- **Check e (executive)**: Is the sender an executive?  
  - **False** (sender is a Project Specialist).
- **Check f (urgent request)**: Is urgent action explicitly requested?  
  - **True** ("This is urgent. Please act immediately...").

## Cautions
- Conditions must be evaluated in strict order. The first true condition determines the priority.
- Default priority (P3) applies only if all six facts are false.
- Urgent requests (f) are prioritized over other factors if not already covered by a, b, or c.
- The presence of a deadline (d) or executive (e) does not override a service failure (a) or customer impact (b).