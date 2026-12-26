# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency levels (P0 to P3) by evaluating conditions in a structured hierarchy.

## Possible Strategies
Evaluate conditions in sequence:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign **P0**.
2. If Stage 1 fails, check if sender is executive (e) or deadline (d) is stated → assign **P1**.
3. If Stages 1 and 2 fail, check if sender explicitly requests urgency (f) or no workaround (c) → assign **P2**.
4. Default to **P3** if none apply.

## Retrieved Lessons
- **email-priority-evaluation-logic** provides the core condition hierarchy for P0-P3.
- **MX-mx10-h04** confirms P0 triggers when a, b, and c are true.
- **MX-mx10-h02** highlights that explicit urgency (f) and deadlines (d) can override lower conditions.
- **MX-mx10-h19** clarifies that deadlines (d) alone can trigger P1 even with service failures (a) if business impact (b) is absent.

## Execution Checklist
1. **Check for P0**:
   - Confirm a (service failure) = true
   - Confirm b (business impact) = true
   - Confirm c (no workaround) = true
   - If all true, assign **P0**.

2. **Check for P1**:
   - If P0 not met, check if e (executive sender) = true OR d (deadline) = true
   - If either true, assign **P1**.

3. **Check for P2**:
   - If P0/P1 not met, check if f (urgent request) = true OR c (no workaround) = true
   - If either true, assign **P2**.

4. **Default to P3**:
   - If none of the above conditions are met, assign **P3**.

## Cautions
- **Condition Order Matters**: Lower priority conditions must not override earlier conditions.
- **Deadline Handling**: A deadline (d) alone can trigger P1 or P0 depending on context.
- **Urgency Overrides**: Explicit urgency (f) or no workaround (c) only apply if higher-stage conditions are false.
- **No Conflicts**: The evaluation assumes mutually exclusive condition triggers based on the task's explicit rules.

Current observations and environment feedback always override this skill.