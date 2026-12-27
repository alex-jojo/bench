# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority using a hierarchical condition check, prioritizing service failures, customer impact, and other critical factors before applying defaults.

## Possible Strategies
1. Check if the email reports a service failure (a) or states a deadline (d). If either is true, assign P0.
2. If neither a nor d is true, check if the customer's business is affected (b) or the sender is an executive (e). If either is true, assign P1.
3. If neither b nor e is true, check if no workaround is available (c) or an urgent request (f) is explicitly made. If either is true, assign P2.
4. If none of the above conditions are met, assign P3.

## Retrieved Lessons
- **MX-mx08-priority-determination**: Uses service failure (a), customer impact (b), workaround availability (c), deadlines (d), executive status (e), and urgent requests (f) to determine priority.

## Execution Checklist
- **Check condition a (service failure)**: The email states the internal processing service is running normally → **false**.
- **Check condition d (deadline)**: Both parties agreed delivery must be completed by 09:00 on November 10 → **true**. Assign **P0**.
- **If condition 1 fails**: 
  - **Check condition b (customer impact)**: Customer confirmed work is blocked → **true**. Assign **P1**.
  - **Check condition e (executive sender)**: Sender is Chief Operating Officer → **true**. Assign **P1**.
  - **Check condition c (no workaround)**: No workaround available → **true**. Assign **P2**.
  - **Check condition f (urgent request)**: Email requests following the usual schedule → **false**. Assign **P3**.

## Cautions
- Conditions are evaluated in strict order (a → d → b → e → c → f).
- Deadlines (d) and executive status (e) are not prioritized over service failures (a).
- Urgent requests (f) override other conditions only if explicitly stated in the email.
- Current observations and environment feedback always override this skill.