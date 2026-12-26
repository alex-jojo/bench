# Email Priority Evaluation by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) using a strict sequence of condition checks that override each other in fixed order.

## Possible Strategies
Evaluate conditions in the following hierarchy:
1. Check for service failure + business impact + no workaround (P0)
2. Check for deadline with executive sender or deadline with urgent request (P1)
3. Check for standalone urgent request (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- **Priority-Evaluation-By-Condition-Order** confirms the exact condition hierarchy: P0 → P1 → P2 → P3 evaluation sequence.
- **Hierarchical-Email-Priority-Evaluation** validates the sequential override pattern where earlier conditions override later ones.
- **MX-mx05-h04** clarifies that (d ∧ e) or (d ∧ f) triggers P1, but only if earlier conditions are false.
- **MX-mx05-h15** confirms that a deadline (d) alone does not justify urgency if the sender explicitly requests usual schedule (¬f).

## Execution Checklist
1. **Check for P0**: Confirm if all of a (service failure), b (business impact), and c (no workaround) are true. If yes, assign **P0**.
2. **Check for P1**: If P0 not met, check if (d ∧ e) or (d ∧ f) is true. If yes, assign **P1**.
3. **Check for P2**: If P0/P1 not met, check if f (urgent request) is true. If yes, assign **P2**.
4. **Default to P3**: If none of the above apply, assign **P3**.

## Cautions
- Strictly follow condition evaluation order (P0 → P1 → P2 → P3). Earlier conditions override later ones.
- Sender role interpretation (e.g., "executive") may require domain knowledge.
- Deadline interpretation depends on explicit time references (e.g., "09:00 on November 10").
- A deadline (d) alone does not justify urgency if the sender explicitly requests usual schedule (¬f).

Current observations and environment feedback always override this skill.