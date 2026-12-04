# Email Priority Evaluation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) through sequential evaluation of service failures, business impact, workaround availability, deadlines, executive senders, and explicit urgency requests.

## Possible Strategies
1. **Check Condition 1 (P0):** If service failure (a), business impact (b), and no workaround (c) are all true, assign **P0** immediately.
2. **Check Condition 2 (P1/P2):** If deadline (d) is stated **and** sender is executive (e), assign **P1**. If deadline (d) or urgency (f) is present without higher-priority conditions, assign **P1** or **P2** based on business impact (b) or workaround status (c).
3. **Check Condition 3 (P2):** If business impact (b) is true **and** no workaround (c) is available, assign **P2**.
4. **Default (P3):** If none of the above conditions apply, assign **P3**.

## Retrieved Lessons
- **email-priority-evaluation-framework:** Hierarchical evaluation of service failures, deadlines, and urgency. P0 takes precedence over all other conditions.
- **MX-mx08-h20:** When a service failure (a), business impact (b), and no workaround (c) are all true, assign **P0** immediately. Deadlines and sender roles are irrelevant if the first condition is met.
- **MX-mx08-h18:** If business impact (b) and no workaround (c) are both true, assign **P1** even if other conditions are false.

## Execution Checklist
1. **Parse Email Content:** Identify indicators for service failure (a), business impact (b), workaround availability (c), deadline (d), sender role (e), and urgency request (f).
2. **Evaluate Conditions in Sequence:**
   - **Condition 1 (P0):** Check if **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true.
   - **Condition 2 (P1/P2):** If **d (deadline)** is stated **and** **e (executive sender)** is true, assign **P1**. If **d (deadline)** or **f (urgent request)** is present without higher-priority conditions, assign **P1** or **P2** based on **b** or **c**.
   - **Condition 3 (P2):** If **b (business impact)** is true **and** **c (no workaround)** is available, assign **P2**.
   - **Default (P3):** If none of the above conditions apply, assign **P3**.

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e → f). P0 takes precedence over all other conditions.
- P3 is the fallback only when no higher conditions are met.
- Executive sender (e) and urgency (f) influence P1/P2 but do not override P0.
- If a deadline (d) is stated but not paired with e or f, it may not be sufficient to trigger P1.

Current observations and environment feedback always override this skill.