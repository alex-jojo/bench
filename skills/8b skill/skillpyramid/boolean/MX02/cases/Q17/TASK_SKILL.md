# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by analyzing service failures, business impact, deadlines, executive involvement, and urgent requests using a standardized evaluation framework.

## Possible Strategies
1. Extract key facts from the email content
2. Check conditions in this order: 
   - (a AND b) OR (d AND e) → P0
   - (c OR f) → P1
   - (e OR f) → P2
   - Default to P3 if all conditions are false

## Retrieved Lessons
- Use standardized condition checks for service failures (a), business impact (b), deadlines (d), and urgency (f).
- Map conditions to priority levels using ordered evaluation as defined in condition-priority-evaluation.
- When a deadline (d) is explicitly stated and the sender is an executive (e), prioritize as P0.

## Execution Checklist
- Check if the email reports a service failure (a) - false
- Check if the customer's business is affected (b) - false
- Check if a deadline is explicitly stated (d) - true
- Check if the sender is an executive (e) - true
- Check if urgent action is requested (f) - false
- Apply condition 1: (d AND e) → true → assign P0

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → d → e → f)
- Avoid assuming deadlines or executive involvement unless explicitly stated
- The presence of a deadline with an executive sender (d AND e) triggers P0 regardless of other factors

Current observations and environment feedback always override this skill.