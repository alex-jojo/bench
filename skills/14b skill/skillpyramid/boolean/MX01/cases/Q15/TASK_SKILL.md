# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) using a strict hierarchical evaluation of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
1. **P0 Check**: Confirm if all three conditions are met: service failure (a), business impact (b), and no workaround (c). If true, assign **P0**.
2. **P1 Check**: If not, check if either (business impact + no workaround) or a deadline (d) is present. If true, assign **P1**.
3. **P2 Check**: If not, check if the sender is an executive (e) or explicitly requests urgent action (f). If true, assign **P2**.
4. **P3 Default**: If none of the above conditions apply, default to **P3**.

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Defines P0 as critical failure + business impact + no workaround.
- **priority-evaluation-framework**: Establishes sequential condition checks for P0 > P1 > P2 > P3.
- **MX-mx01-h20**: Urgent requests (f) override default priority when service failure (a) is false.
- **MX-mx01-h12**: When d and e are true but f is false, P1 may be incorrect if f is required for P1.
- **MX-mx01-h13**: If a, b, c, e, f are true but P0 is not triggered, policy may require additional constraints.

## Execution Checklist
1. **Identify all six facts (a-f)** from the email content:
   - a: Service failure? (False in this case)
   - b: Business impact? (True: customer's work is blocked)
   - c: No workaround? (True: no workaround available)
   - d: Deadline stated? (True: delivery by 09:00 on November 10)
   - e: Sender is executive? (True: Chief Operating Officer)
   - f: Urgent request? (True: "This is urgent. Please act immediately")

2. **Evaluate conditions in strict order**:
   - **P0 Check**: a AND b AND c → False (a is false)
   - **P1 Check**: (b AND c) OR d → True (both b AND c and d are true)
   - **P2 Check**: e OR f → True (both e and f are true, but P1 is already met)

3. **Assign priority**:
   - Since **P1** is the first true condition, assign **P1**.

## Cautions
- **Strict evaluation order**: Conditions must be checked in sequence (P0 > P1 > P2 > P3).
- **Deadline vs urgency**: A stated deadline (d) can trigger P1 even without business impact.
- **Executive sender (e)** and urgency request (f) only apply if higher conditions (P0/P1) are false.
- **Ambiguity in policy**: If P1 conditions are met but feedback indicates P1 is incorrect, re-evaluate if f is explicitly required for P1 (as in MX-mx01-h12).

Current observations and environment feedback always override this skill.