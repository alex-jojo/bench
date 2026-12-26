# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using the organization's policy based on explicit conditions (a-f).

## Possible Strategies
Evaluate conditions in strict order: 
1. **P0**: If service failure (a), business impact (b), and workaround exists (¬c) are all true.
2. **P1**: If no workaround (c) or deadline (d) is present.
3. **P2**: If sender is executive (e) or urgent action requested (f).
4. **P3**: Default if no higher conditions apply.

## Retrieved Lessons
- **Service-Failure-Business-Impact-No-Workaround-P0**: Assign **P0** when service failure (a), business impact (b), and no workaround (c) are all confirmed. This overrides other conditions.
- **priority-evaluation-ordered-conditions**: Evaluate conditions strictly in order: P0 → P1 → P2 → P3. Lower-level skills must not bypass this hierarchy.

## Execution Checklist
1. **Check P0**: Verify if **a (service failure)**, **b (business impact)**, and **¬c (workaround exists)** are all true. If yes, assign **P0**.
2. **Check P1**: If P0 is not met, verify if **c (no workaround)** or **d (deadline)** is true. If yes, assign **P1**.
3. **Check P2**: If P0/P1 not met, check if **e (executive sender)** or **f (urgent request)** is true. If yes, assign **P2**.
4. **Default to P3**: If none apply, assign **P3**.

## Cautions
- **Strict Evaluation Order**: Always evaluate conditions in the sequence P0 → P1 → P2 → P3. Lower conditions must not override higher ones.
- **Condition Conflicts**: Ensure each of the six facts (a-f) is used exactly once across conditions.
- **Workaround Clarification**: If **c (no workaround)** is true, it may trigger P1, but **a + b + c** together should trigger **P0** per retrieved skill.
- **Sender Instructions**: If sender is executive (e) but requests usual schedule (f is false), do not escalate to P2 unless P0/P1 conditions fail.

Current observations and environment feedback always override this skill.