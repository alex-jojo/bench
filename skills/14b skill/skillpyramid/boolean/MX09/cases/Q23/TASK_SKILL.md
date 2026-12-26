# Email Priority Assignment via Hierarchical Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if the sender is an executive (e) → assign P0
2. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
3. Check if business impact (b) and deadline (d) are true → assign P1
4. Check if deadline (d) or urgent request (f) is true → assign P2
5. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **email-priority-assignment-hierarchical-evaluation**: Uses boolean fact combinations for priority assignment. Conditions must be evaluated in exact order (e → a+b+c → b+d → d/f).
- **MX-mx09-h20**: If service failure (a), customer impact (b), and no workaround (c) are all present, assign **P0** even if a deadline (d) is mentioned.
- **MX-mx09-h04**: If an email explicitly requests urgent action (f = true) and no higher conditions are met, prioritize it as **P2**.

## Execution Checklist
1. **Identify sender role**: Check if the sender is an executive (e). If true, assign **P0** immediately.
2. **Check for critical failure**: Confirm if service failure (a), business impact (b), and no workaround (c) are all true. If true, assign **P0**.
3. **Evaluate impact and deadline**: If business impact (b) and deadline (d) are both true, assign **P1**.
4. **Check for urgency or deadline**: If either deadline (d) or urgent request (f) is true, assign **P2**.
5. **Default to P3**: If none of the above conditions are met, assign **P3**.

## Cautions
- Conditions must be evaluated in strict sequence (e → a+b+c → b+d → d/f).
- No parallel evaluation of conditions.
- Default to **P3** only when all conditions are false.
- Priority levels are strictly determined by the first true condition in the evaluation sequence.
- The presence of a deadline (d) alone does not override higher conditions like a+b+c.

Current observations and environment feedback always override this skill.