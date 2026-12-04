# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined email conditions in a specific order to assign a priority level (P0-P3) based on organizational rules.

## Possible Strategies
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → P0
2. If not, check if deadline (d) and executive sender (e) are true → P0
3. If not, check if deadline (d) and urgent request (f) are true → P0
4. If not, check if executive sender (e) and urgent request (f) are true → P0
5. If not, check if service failure (a) and deadline (d) are true → P0
6. If not, check if service failure (a) and business impact (b) are true → P1
7. If not, check if urgent request (f) or no workaround (c) is true → P2
8. If not, check if deadline (d) or executive sender (e) is true → P1
9. If not, check if service failure (a) is true → P1
10. If not, check if business impact (b) is true → P1
11. If none apply, default to P3

## Retrieved Lessons
- From `email-priority-condition-evaluation`: Evaluate conditions in strict sequence, with P0 taking precedence for combinations of service failure, business impact, and no workaround.
- From `MX-mx02-h10`: A deadline (d) and urgent request (f) from any sender triggers P0, even if service is functional.
- From `MX-mx02-h17`: A deadline (d) and urgent request (f) alone are insufficient for higher priority unless paired with service failure (a) or business impact without workaround (b ∧ ¬c).

## Execution Checklist
1. Identify if all of a (service failure), b (business impact), and c (no workaround) are true → assign P0
2. If not, check if d (deadline) and e (executive sender) are both true → assign P0
3. If not, check if d (deadline) and f (urgent request) are both true → assign P0
4. If not, check if e (executive sender) and f (urgent request) are both true → assign P0
5. If not, check if a (service failure) and d (deadline) are both true → assign P0
6. If not, check if a (service failure) and b (business impact) are both true → assign P1
7. If not, check if f (urgent request) or c (no workaround) is true → assign P2
8. If not, check if d (deadline) or e (executive sender) is true → assign P1
9. If not, check if a (service failure) is true → assign P1
10. If not, check if b (business impact) is true → assign P1
11. If none apply, assign P3 as default

## Cautions
- Conditions must be evaluated in strict sequence; earlier conditions override later ones.
- Executive sender (e) only affects priority if paired with urgent request (f) or deadline (d).
- No workaround (c) alone triggers P2 only if no higher conditions apply.
- Default to P3 only when all conditions fail, not as a fallback for ambiguous cases.

Current observations and environment feedback always override this skill.