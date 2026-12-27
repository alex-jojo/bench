# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority using a hierarchical condition check, prioritizing service failures, customer impact, and other critical factors before applying defaults.

## Possible Strategies
1. Check for service failure (a) or deadline (d) to assign P0.
2. If not, check for customer impact (b) or executive sender (e) to assign P1.
3. If not, check for no workaround (c) or urgent request (f) to assign P2.
4. Default to P3 if none of the above conditions are met.

## Retrieved Lessons
- **MX-mx08-priority-determination**: Analyzes service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests to determine priority.

## Execution Checklist
- **Check for service failure (a)**: The email reports a service failure (yes).
- **Check for deadline (d)**: The email states a deadline (yes).
- **Check for customer impact (b)**: The customer's work is blocked (yes).
- **Check for executive sender (e)**: Sender is a COO (yes).
- **Check for urgent request (f)**: Sender explicitly asks for immediate action (yes).
- **Check for workaround availability (c)**: A workaround is available (no).

## Cautions
- Conditions are evaluated in strict order (a → b → c → d).
- Deadlines and executive status may override default logic if they align with higher priority criteria.
- Always verify that all six facts (a-f) are evaluated exactly once across the three conditions.