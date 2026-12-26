# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign email priority (P0-P3) using a structured hierarchy of conditions: (a ∧ b ∧ ¬c) → P0, (c ∨ d) → P1, (e ∨ f) → P2, else P3.

## Possible Strategies
1. Evaluate conditions in strict sequence: P0 → P1 → P2 → P3.
2. Confirm explicit presence of facts (a-f) in the email.
3. Apply retrieved lessons about P0 overriding lower conditions when all three factors (a,b,c) are true.

## Retrieved Lessons
- **Service-Failure-Business-Impact-No-Workaround-P0**: Assign P0 when a (service failure), b (business impact), and c (no workaround) are all explicitly true. This overrides lower conditions.
- **priority-evaluation-ordered-conditions**: Evaluate conditions in strict order with P0 → P1 → P2 → P3 hierarchy.
- **email-priority-evaluation-framework**: Confirm hierarchical condition checks with logical operators.

## Execution Checklist
1. **Check P0 condition**: 
   - If a (service failure), b (business impact), and c (no workaround) are all explicitly true → assign **P0** immediately.
2. **Check P1 condition** (if P0 not met):
   - If c (no workaround) or d (deadline) is true → assign **P1**.
3. **Check P2 condition** (if P0/P1 not met):
   - If e (executive sender) or f (urgent request) is true → assign **P2**.
4. **Default to P3** if none of the above conditions apply.

## Cautions
- Ensure strict evaluation order: P0 → P1 → P2 → P3.
- Verify that all logical operators (AND/OR) are correctly applied.
- Do not assume urgency (e/f) overrides conditions unless no higher-priority conditions are met.
- Confirm no overlapping fact usage across conditions.

Current observations and environment feedback always override this skill.