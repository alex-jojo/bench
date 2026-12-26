# Email Priority Assignment via Hierarchical Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in this strict order:
1. **Critical Failure Check**: If service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. **Impact + Deadline Check**: If business impact (b) and deadline (d) are true → assign P1
3. **Deadline/Urgency Check**: If deadline (d) or urgent request (f) is true → assign P2
4. **Default Priority**: If none of the above apply → assign P3

## Retrieved Lessons
- **email-priority-assignment-hierarchical-evaluation**: Confirms that conditions must be evaluated in strict sequence, with the first true condition determining the priority.
- **MX-mx09-h20**: Emphasizes that a service failure (a), business impact (b), and no workaround (c) together trigger P0, even if a deadline (d) is not explicitly stated.
- **MX-mx09-h04**: Highlights that urgent requests (f) alone trigger P2, but only if higher-priority conditions are false.

## Execution Checklist
1. **Check for Critical Failure**:
   - Confirm if the email reports a service failure (a = true)
   - Confirm if the customer's business is affected (b = true)
   - Confirm if no workaround is available (c = true)
   - If all three are true → Assign **P0**

2. **Check for Impact + Deadline**:
   - If the above step is false, check if business impact (b = true) and a deadline (d = true)
   - If both are true → Assign **P1**

3. **Check for Deadline or Urgency**:
   - If the above steps are false, check if a deadline (d = true) or urgent request (f = true)
   - If either is true → Assign **P2**

4. **Default Priority**:
   - If none of the above conditions are met → Assign **P3**

## Cautions
- **Strict Evaluation Order**: Conditions must be evaluated in the exact sequence specified (a+b+c → b+d → d/f). Parallel evaluation or skipping conditions is invalid.
- **Executive Role (e)**: The sender being an executive (e = true) only matters if all higher-priority conditions (a+b+c, b+d) are false. In this case, e is true but does not override the P0 assignment because a+b+c are all true.
- **Deadline (d) Alone**: A deadline alone (d = true) without business impact (b) or service failure (a) does not trigger P1 unless b is also true.
- **Urgent Request (f)**: An explicit request for urgent action (f = true) only triggers P2 if higher-priority conditions are false.

Current observations and environment feedback always override this skill.