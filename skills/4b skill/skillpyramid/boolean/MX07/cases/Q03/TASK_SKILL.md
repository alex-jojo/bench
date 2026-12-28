# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If a is false, check if customer business is affected (b). If true, assign P1.
3. If b is false, check if no workaround is available (c). If true, assign P2.
4. If c is false, check if a deadline is stated (d). If true, assign P0.
5. If d is false, check if sender is executive (e). If true, assign P2.
6. If e is false, check if urgent request is explicitly made (f). If true, assign P0.
7. If none apply, default to P3.

## Retrieved Lessons
- **priority-determination**: Evaluates conditions in sequence (a → b → c → d → e → f), with deadlines (d) and executive status (e) having priority over customer impact (b).
- **MX-mx07-h06**: Standardized condition-checking process for service failure, customer impact, deadlines, and executive status.
- **MX-mx07-h08**: Emphasizes deadline (d) and executive (e) priority over customer impact (b).
- **MX-mx07-h09**: Highlights that service failure (a) overrides other conditions (including deadlines and executives).

## Execution Checklist
- **Check a (Service Failure)**: The email reports a service failure (true). → **P0**
- **Check b (Customer Impact)**: Customer's business is unaffected (false). → Skip.
- **Check c (Workaround Availability)**: Workaround is available (false). → Skip.
- **Check d (Deadline)**: Deadline stated (true). → But a is already true, so skip.
- **Check e (Executive Status)**: Sender is executive (true). → But a is already true, so skip.
- **Check f (Urgent Request)**: Sender requests usual schedule (false). → But a is already true, so skip.
- **Default (P3)**: Not applicable since a is true.

## Cautions
- Conditions must be evaluated in strict sequence (a → b → c → d → e → f).
- Deadlines (d) and executive status (e) have priority over customer impact (b) **only if** earlier conditions (a, c) are false.
- Urgent requests (f) override all conditions **except** service failure (a).
- Workaround availability (c) takes precedence over customer impact (b) **if** c is true.
- Current observations and environment feedback always override this skill.