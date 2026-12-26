# Determine Email Priority Based on Conditions and Default

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process to determine urgency based on service failure, customer impact, workaround availability, and executive/urgent request factors.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   - Check if the sender is an executive (e) or explicitly asks for urgent action (f). If true, apply the logic from **MX-mx08-h02**.
   - Otherwise, default to **P3**.

## Retrieved Lessons
- **determine-email-priority-based-on-conditions-and-default**: Structured evaluation of service failure, customer impact, workaround availability, and executive/urgent request factors.
- **mx-mx08-h02**: Logic for handling executive/urgent requests when no other conditions apply.

## Execution Checklist
1. **Check for service failure (a)**: The email states the internal processing service is running normally → **False**.
2. **Check for customer impact (b)**: The customer's work is blocked → **True**. Assign **P1**.
3. **Check for no workaround (c)**: A workaround is available → **False**.
4. **Check for executive/urgent request (e/f)**: Sender is a Project Specialist (not executive), and the email requests to follow the usual schedule → **False**.

## Cautions
- Conditions (a, b, c) must be evaluated in strict order. 
- Default priority (P3) applies only when all conditions are false and no urgent request is made.
- The deadline (d) is not a condition in this framework but may influence the default case if no other conditions apply.