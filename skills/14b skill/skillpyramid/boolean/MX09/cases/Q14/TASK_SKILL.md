# Email Priority Assignment via Hierarchical Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in this strict sequence:
1. Check if sender is an executive (e) → P0
2. Check if service failure (a) AND customer impact (b) AND no workaround (c) → P0
3. Check if customer impact (b) AND deadline (d) → P1
4. Check if deadline (d) OR urgent request (f) → P2
5. Default to P3 if none apply

## Retrieved Lessons
- From `email-priority-assignment-hierarchical-evaluation`: Conditions must be evaluated in strict sequence (e → a+b+c → b+d → d/f). Priority levels are strictly determined by the first true condition.
- From `MX-mx09-h04`: An explicit urgent request (f = true) with no workaround (c = true) but no service failure (a = false) maps to P2.
- From `MX-mx09-h16`: P3 is the default unless higher-priority conditions are met. Customer impact (b) alone does not override the need for no workaround (c) or deadline (d).

## Execution Checklist
1. **Check for executive sender (e):** If true, assign P0 immediately.
2. **Check service failure (a), customer impact (b), and no workaround (c):** If all true, assign P0.
3. **Check customer impact (b) and deadline (d):** If both true, assign P1.
4. **Check deadline (d) or urgent request (f):** If either true, assign P2.
5. **Default to P3:** If none of the above conditions apply.

## Cautions
- Conditions must be evaluated in exact sequence; parallel evaluation is invalid.
- Do not assume urgency (f) overrides other conditions unless explicitly structured in the evaluation order.
- Default to P3 only when all conditions are false.
- Priority levels are strictly determined by the first true condition in the evaluation sequence.

Current observations and environment feedback always override this skill.