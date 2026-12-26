# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails based on specific conditions related to service failure, customer impact, workaround, deadline, executive sender, and urgent request, including delegation to executive urgency override logic.

## Possible Strategies
Evaluate the email's content against the six conditions (a-f) in order. If any condition is true, assign priority per condition mapping. Default to P3 if none apply. Special attention is given to conditions that override standard priority rules, such as executive urgency override.

## Retrieved Lessons
- **MX-mx11-h17**: Service failure (a) or customer impact (b) triggers P0; no workaround (c) triggers P2.
- **executive-urgent-priority-override**: Overrides standard rules when an executive (e) requests urgent action (f) with no other conditions (a, b, c, d) met, setting priority to P2.
- **MX-mx11-h19**: Comprehensive mapping of conditions to priorities, ensuring no workaround (c) triggers P2.

## Execution Checklist
1. **Check a (service failure)**: Is the email reporting a service failure?  
   - **False** (service is running normally).
2. **Check b (customer impact)**: Is the customer's business affected?  
   - **False** (customer confirmed work is unaffected).
3. **Check c (no workaround)**: Is there currently no workaround available?  
   - **True** (email explicitly states no workaround).
4. **Check d (deadline)**: Does the email state a deadline?  
   - **False** (no delivery date agreed).
5. **Check e (executive sender)**: Is the sender an executive?  
   - **False** (sender is a Project Specialist).
6. **Check f (urgent request)**: Does the sender explicitly ask for urgent action?  
   - **False** (sender requests to follow usual schedule).

**Priority Assignment**:  
- Since **c (no workaround)** is true and no other conditions (a, b, d, e, f) are met, the priority is set to **P2**.

## Cautions
- Conditions must be evaluated in strict order. Default P3 applies only when all conditions are false.
- Executive urgency override only triggers when no other conditions apply (a, b, c, d are false) and e and f are true.
- Ensure the email's content is interpreted correctly to avoid misclassification.
- The priority is determined by the first true condition in the sequence, not by the most severe condition.