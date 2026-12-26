# Determine Email Priority Based on Conditions and Default

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process to determine urgency based on service failure, customer impact, workaround availability, and executive/urgent request factors.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   - Check if the email states a deadline (d). If true, assign **P0**.
   - Check if the sender is an executive (e). If true, assign **P0**.
   - Check if the sender explicitly asks for urgent action (f). If true, assign **P0**.
   - Default to **P3**.

## Retrieved Lessons
- **a**: The email reports a service failure (e.g., "internal processing service has failed").
- **b**: The customer's business is affected (e.g., "work is blocked and cannot proceed").
- **c**: No workaround is available (e.g., "no workaround available for this request").
- **d**: The email states a deadline (e.g., "delivery must be completed by 09:00 on November 10").
- **e**: The sender is an executive (e.g., "Chief Operating Officer").
- **f**: The sender explicitly asks for urgent or immediate action (e.g., "This is urgent. Please act immediately").

## Execution Checklist
- **Check condition a**: Is the email reporting a service failure? (e.g., "internal processing service has failed") → **Yes** → Assign **P0**.
- **If a is false**: Check condition b → Is the customer's business affected? (e.g., "work is blocked and cannot proceed") → **Yes** → Assign **P1**.
- **If b is false**: Check condition c → Is no workaround available? (e.g., "no workaround available for this request") → **Yes** → Assign **P2**.
- **If c is false**: Check condition d → Is there a stated deadline? (e.g., "delivery must be completed by 09:00 on November 10") → **Yes** → Assign **P0**.
- **If d is false**: Check condition e → Is the sender an executive? (e.g., "Chief Operating Officer") → **Yes** → Assign **P0**.
- **If e is false**: Check condition f → Does the sender explicitly ask for urgent action? (e.g., "This is urgent. Please act immediately") → **Yes** → Assign **P0**.
- **If all conditions are false**: Default to **P3**.

## Cautions
- Conditions (a, b, c, d, e, f) must be evaluated in order of priority: a → b → c → d → e → f.
- Ensure that the email content is fully analyzed for all six factors before applying the default.
- The deadline (d) is only relevant if a, b, c are false. The sender's role (e) and urgent request (f) are only relevant if a, b, c, d are false.
- The default priority (P3) applies only when none of the conditions are met and no urgent request is made.