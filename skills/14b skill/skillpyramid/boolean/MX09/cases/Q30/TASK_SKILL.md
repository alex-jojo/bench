# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
1. **Executive Priority Check**: If the sender is an executive (e = true) → assign P0
2. **Critical Failure Check**: If service failure (a), business impact (b), and no workaround (c) are all true → assign P0
3. **Impact + Deadline Check**: If business impact (b) and deadline (d) are true → assign P1
4. **Deadline/Urgency Check**: If deadline (d) or urgent request (f) is true → assign P2
5. **Default Priority**: If none of the above conditions apply → assign P3

## Retrieved Lessons
- **email-priority-assignment-hierarchical-evaluation**: Conditions must be evaluated in strict sequence (e → a+b+c → b+d → d/f) with the first true condition determining the priority.
- **MX-mx09-h20**: A service failure (a), customer impact (b), and no workaround (c) combination always triggers P0 regardless of deadlines (d).
- **MX-mx09-h04**: An explicit urgent request (f = true) triggers P2 unless higher-priority conditions (e.g., a+b+c) are also met.

## Execution Checklist
1. **Check for Executive Sender**: If the sender is an executive (e = true), assign **P0** immediately.
2. **Check for Critical Failure**: If service failure (a), business impact (b), and no workaround (c) are all true, assign **P0**.
3. **Check for Impact + Deadline**: If business impact (b) and a deadline (d) are true, assign **P1**.
4. **Check for Deadline or Urgent Request**: If a deadline (d) or urgent request (f) is true, assign **P2**.
5. **Default to P3**: If none of the above conditions are met, assign **P3**.

## Cautions
- Conditions must be evaluated in **strict order** (e → a+b+c → b+d → d/f). Do not skip or reorder conditions.
- **Deadline proximity** is not weighted differently from distant deadlines in the evaluation.
- An **executive sender (e)** must be explicitly stated to trigger P0.
- **Explicit urgency request (f)** is required to trigger P2 unless higher-priority conditions are met.

Current observations and environment feedback always override this skill.