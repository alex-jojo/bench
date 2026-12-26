# Determine Email Priority Based on Conditions and Default

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process to determine urgency based on service failure, customer impact, workaround availability, and executive/urgent request factors.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   - If the sender is an executive (e) or explicitly asks for urgent action (f), apply the logic from **MX-mx08-h02**.
   - Otherwise, default to **P3**.

## Retrieved Lessons
- **determine-email-priority-based-on-conditions-and-default**: Structured evaluation of service failure, customer impact, and workaround availability.
- **MX-mx08-h02**: Priority logic for executive/urgent requests when primary conditions (a, b, c) are not met.

## Execution Checklist
- **Check for service failure (a)**: The email reports a service failure? (False in this case)
- **Check for customer impact (b)**: Is the customer's business affected? (True: "customer has confirmed their work is blocked")
- **Check for no workaround (c)**: Is there no workaround available? (True: "There is currently no workaround available for this request")
- **Check for executive sender (e)**: Is the sender an executive? (True: "Chief Operating Officer")
- **Check for urgent request (f)**: Does the sender explicitly ask for urgent action? (True: "This is urgent. Please act immediately...")

## Cautions
- Conditions (a, b, c) must be evaluated in strict order. 
- Default priority (P3) applies only when a, b, c are all false and no urgent request (f) is present.
- The presence of a deadline (d) does not override the priority determined by conditions a, b, c.
- Executive status (e) and urgent request (f) only influence the default priority when a, b, c are false.

Current observations and environment feedback always override this skill.