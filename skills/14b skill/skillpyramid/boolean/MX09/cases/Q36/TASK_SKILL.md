# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in this strict sequence:
1. Check if sender is executive (e) → P0
2. Check if service failure + business impact + no workaround (a AND b AND c) → P0
3. Check if business impact + deadline (b AND d) → P1
4. Check if deadline OR urgent request (d OR f) → P2
5. Default to P3 if all conditions false

## Retrieved Lessons
- **email-priority-assignment-hierarchical-evaluation**: Confirms conditions must be evaluated in strict sequence with P0 being highest priority
- **MX-mx09-h04**: Demonstrates that urgent request (f) alone maps to P2 when lower conditions are unmet
- **MX-mx09-h16**: Clarifies that P3 is default unless higher conditions are met, even with business impact (b) alone

## Execution Checklist
1. Parse email content to identify all six boolean facts (a-f)
2. Evaluate conditions in strict sequence:
   - If e is true → assign P0
   - Else if a AND b AND c are true → assign P0
   - Else if b AND d are true → assign P1
   - Else if d OR f is true → assign P2
   - Else → assign P3
3. Ensure no condition is evaluated after the first true match

## Cautions
- Conditions must be evaluated in exact order (e → a+b+c → b+d → d/f)
- No parallel evaluation of conditions
- Default to P3 only when all conditions are false
- Priority levels are strictly determined by the first true condition in the evaluation sequence

Current observations and environment feedback always override this skill.