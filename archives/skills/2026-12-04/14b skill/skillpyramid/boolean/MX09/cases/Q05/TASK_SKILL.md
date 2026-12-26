# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failure, business impact, deadlines, executive senders, and urgency requests.

## Possible Strategies
1. Check for P0: Confirm service failure (a), business impact (b), and no workaround (c) are all true.
2. Check for P1: Confirm deadline (d) or executive sender (e) is true.
3. Check for P2: Confirm urgent request (f) is true.
4. Default to P3 if none apply.

## Retrieved Lessons
- **email-priority-evaluation-hierarchy**: Establishes the evaluation order: (a+b+c) → P0; (d/e) → P1; f → P2; default → P3.
- **MX-mx09-h02**: Deadlines (d) or executive senders (e) trigger P1 even without business impact if higher conditions fail.
- **MX-mx09-h13**: Urgent requests (f) override lower conditions but require explicit "urgent/immediate" language.
- **MX-mx09-h06**: Deadlines (d) with no workaround (c) trigger P2 if f is false, but this is secondary to P0/P1.

## Execution Checklist
1. **Check for P0**:
   - Confirm **a (service failure)** is true.
   - Confirm **b (business impact)** is true.
   - Confirm **c (no workaround)** is true.
   - If all true → assign **P0**.

2. **Check for P1**:
   - Confirm **d (deadline)** is true OR **e (executive sender)** is true.
   - If true → assign **P1**.

3. **Check for P2**:
   - Confirm **f (urgent request)** is explicitly true (sender uses "urgent/immediate" language).
   - If true → assign **P2**.

4. **Default to P3**:
   - If none of the above conditions apply → assign **P3**.

## Cautions
- Always evaluate conditions in strict order; stop at the first true condition.
- "Follow the usual schedule" explicitly negates urgency (f = false).
- Do not assume unmentioned facts (e.g., deadlines not stated are false).
- Executive sender (e) alone triggers P1 even without a deadline (d).

Current observations and environment feedback always override this skill.