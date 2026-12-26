# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority labels (P0-P3) by evaluating conditions in a predefined hierarchy, where earlier conditions override later ones.

## Possible Strategies
Evaluate conditions in strict sequence: check for service failure + business impact + no workaround (P0), then deadline + executive or deadline + urgency (P1), then explicit urgency request (P2), defaulting to P3 if none apply.

## Retrieved Lessons
- **Priority-Evaluation-By-Condition-Order**: Confirms the exact condition sequence for P0/P1/P2/P3: (a ∧ b ∧ c) → P0; ((d ∧ e) ∨ (d ∧ f)) → P1; f → P2; else P3.
- **Hierarchical-Email-Priority-Evaluation**: Reinforces strict sequential evaluation with no shortcuts.
- **MX-mx05-h04**: Demonstrates that (d ∧ e) without f maps to P1, not P0.
- **MX-mx05-h16**: Shows that a, b, c, e without d/f should map to P1, not P0.
- **MX-mx05-h05**: Highlights that a, b, c, e with f but no d still maps to P3 if a is false.

## Execution Checklist
1. **Check P0**: Confirm if all of a (service failure), b (business impact), and c (no workaround) are true. If yes, assign **P0**.
2. **Check P1**: If P0 not met, evaluate if (d (deadline) ∧ e (executive)) OR (d ∧ f (urgent request)) is true. If yes, assign **P1**.
3. **Check P2**: If P1 not met, check if f (urgent request) is explicitly true. If yes, assign **P2**.
4. **Default to P3**: If none of the above apply, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order (P0 → P1 → P2 → P3). No condition can be skipped or reordered.
- Executive status (e) only matters in the P1 condition.
- Urgency request (f) is only true for explicit "urgent/immediate" language.
- A service failure (a) alone is insufficient for P0 without b (business impact) and c (no workaround).

Current observations and environment feedback always override this skill.