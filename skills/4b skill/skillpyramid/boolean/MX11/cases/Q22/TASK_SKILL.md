# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on predefined conditions related to service failure, customer impact, workarounds, deadlines, sender role, and urgent requests.

## Possible Strategies
Evaluate the email against six conditions in order: service failure (a), customer impact (b), no workaround (c), deadline (d), sender as executive (e), and urgent request (f). The first true condition determines the priority. If none are true, the default (P3) is used.

## Retrieved Lessons
- **MX-mx11-h02**: No workaround (c) is a strong indicator for P2.
- **MX-mx11-h13**: No workaround (c) maps to P1.
- **MX-mx11-h09**: Executive role (e) and deadline (d) may justify P2.
- **MX-mx11-h10**: Urgent request (f) directly elevates priority to P0.
- **MX-mx11-h08**: Executive role (e) and urgent request (f) may override other conditions.

## Execution Checklist
1. **Service Failure (a)**: Is the internal processing service running normally? (False in this case)
2. **Customer Impact (b)**: Is the customer's business affected? (True, as their work is blocked)
3. **No Workaround (c)**: Is there currently no workaround available? (True, as stated in the email)
4. **Deadline (d)**: Is there a stated deadline? (True, November 10, 09:00)
5. **Executive Role (e)**: Is the sender an executive? (True, Chief Operating Officer)
6. **Urgent Request (f)**: Does the sender explicitly ask for urgent action? (False, as they request to follow the usual schedule)

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f). Prioritize the first true condition.
- Default to P3 only if all conditions are false.
- Executive role (e) and urgent request (f) are not part of the three conditions but may influence the priority if included in a combined condition.
- The presence of multiple true conditions (e.g., b and c) may require re-evaluation of the priority hierarchy.