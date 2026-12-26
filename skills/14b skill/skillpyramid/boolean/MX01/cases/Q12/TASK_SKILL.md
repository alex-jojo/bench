# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a structured hierarchy of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
1. **P0 Check**: Confirm if service failure (a), business impact (b), and no workaround (c) are all true.
2. **P1 Check**: If P0 fails, check if either (business impact + no workaround) or a deadline (d) is present.
3. **P2 Check**: If P1 fails, check if the sender is an executive (e) or explicitly requests urgent action (f).
4. **P3 Default**: Assign P3 if none of the above conditions apply.

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Defines P0 as requiring service failure + business impact + no workaround.
- **priority-evaluation-framework**: Establishes P1 as business impact + deadline/no workaround.
- **MX-mx01-h20**: Urgent requests (f) can override default priority when no higher conditions apply.
- **MX-mx01-h12**: If deadline (d) and executive sender (e) are true but no urgent request (f), P1 may be incorrect if conditions explicitly require f for P1.

## Execution Checklist
1. **Check for P0 Conditions**:
   - Confirm service failure (a) is true.
   - Confirm business impact (b) is true.
   - Confirm no workaround (c) is true.
   - If all true, assign **P0**.

2. **Check for P1 Conditions**:
   - If P0 not met, check if (b AND c) OR deadline (d) is true.
   - If true, assign **P1**.

3. **Check for P2 Conditions**:
   - If P1 not met, check if sender is executive (e) OR explicit urgent request (f) is true.
   - If true, assign **P2**.

4. **Default to P3**:
   - If none of the above conditions apply, assign **P3**.

## Cautions
- **Strict Evaluation Order**: Conditions must be evaluated in sequence (P0 > P1 > P2 > P3). Higher conditions override lower ones.
- **Urgent Requests (f)**: While f triggers P2, it only applies if no higher conditions (P0 or P1) are met.
- **Deadline (d) and Executive (e)**: If d and e are true but f is false, ensure the priority logic explicitly requires f for P1 to avoid mislabeling (as seen in MX-mx01-h12).
- **No Workaround (c)**: A workaround (¬c) may mitigate urgency but does not override deadlines (d) or executive requests (e).

Current observations and environment feedback always override this skill.