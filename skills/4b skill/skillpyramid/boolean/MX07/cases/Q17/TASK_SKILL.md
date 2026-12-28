# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P1.
3. If no customer impact, check if no workaround is available (c). If true, assign P2.
4. If no workaround, check if a deadline is stated (d). If true, assign P0.
5. If no deadline, check if sender is an executive (e). If true, assign P2.
6. If no executive, check if urgent request is explicitly made (f). If true, assign P0.
7. If none apply, default to P3.

## Retrieved Lessons
- **priority-determination**: Evaluates conditions in strict sequence (a → b → c → d → e → f), with deadlines (d) and executive status (e) having priority over customer impact (b).
- **MX-mx07-h06**: Confirms that deadlines and executive status override customer impact in priority evaluation.
- **MX-mx07-h05**: Emphasizes that workaround availability (c) takes precedence over customer impact (b).

## Execution Checklist
- **Check service failure (a)**: The email states the internal processing service is running normally → **false**.
- **Check customer impact (b)**: The customer confirms their work is unaffected → **false**.
- **Check workaround availability (c)**: A workaround is explicitly available → **false**.
- **Check deadline (d)**: Delivery must be completed by 09:00 on November 10 → **true**.
- **Check executive status (e)**: Sender is Chief Operating Officer (executive) → **true**.
- **Check urgent request (f)**: Sender requests to follow the usual schedule → **false**.

**Priority Assignment**: The first true condition is **d (deadline)**, so assign **P0**.

## Cautions
- Always evaluate conditions in strict sequence (a → b → c → d → e → f).
- Deadlines (d) and executive status (e) override customer impact (b) even if both are true.
- If a deadline is stated (d), it directly overrides all other conditions except service failure (a).
- Ensure the email explicitly states a deadline (e.g., "must be completed by 09:00 on November 10") to trigger P0.
- If the sender is an executive (e), it may influence the priority but only after checking deadlines (d).
- The default P3 applies only when none of the conditions are true.