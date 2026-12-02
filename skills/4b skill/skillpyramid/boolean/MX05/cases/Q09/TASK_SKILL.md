# Hierarchical Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically determine the priority of an email by evaluating a predefined hierarchy of conditions. The first true condition in the hierarchy determines the priority, with P0 being the most urgent and P3 the least.

## Possible Strategies
1. **Check for service failure (a)**: If the email reports a service failure, assign P0 immediately.
2. **Check if business is affected (b)**: If no service failure is reported but business is impacted, assign P1.
3. **Check for no workaround (c)**: If no workaround is available, assign P2.
4. **Check for deadline (d)**: If a deadline is stated, assign P1.
5. **Check if sender is executive (e)**: If the sender is an executive, assign P1.
6. **Check for urgent request (f)**: If the sender explicitly asks for urgent action, assign P0.

## Retrieved Lessons
- **MX-mx05-h08**: Delegates to hierarchical-priority-assessment when service failure and business impact are reported.
- **MX-mx05-h07**: Uses a structured hierarchy of conditions (a-f) to determine priority.
- **MX-mx05-h06**: Ensures "no workaround available" (c) takes precedence over other conditions when true.

## Execution Checklist
- **Check condition a (service failure)**: The email states "internal processing service has failed" → **True**. Assign **P0**.
- **Check condition b (business affected)**: The customer's work is blocked → **True**, but **a** is already true, so no further checks needed.
- **Check condition c (no workaround)**: The email states a workaround is available → **False**.
- **Check condition d (deadline)**: Delivery must be completed by 09:00 on November 10 → **True**, but **a** is already true.
- **Check condition e (executive sender)**: Sender is a Chief Operating Officer → **True**, but **a** is already true.
- **Check condition f (urgent request)**: Sender asks to follow the usual schedule → **False**.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f). The first true condition determines the priority.
- The default (P3) applies only if none of the conditions are met.
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts, but they are checked only after higher-priority conditions like service failure (a) are evaluated.
- The sender's request to follow the usual schedule (f) explicitly negates urgent action, making f false.