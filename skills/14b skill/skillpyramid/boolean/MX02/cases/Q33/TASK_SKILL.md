# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating six predefined conditions in a specific order according to organizational rules.

## Possible Strategies
Evaluate conditions in the following sequence:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → P0
2. Check if executive sender (e) and urgent request (f) are both true → P0
3. Check if deadline (d) is stated → P1
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- From `email-priority-condition-evaluation`: Conditions must be evaluated in strict sequence with P0 being the highest priority.
- From `MX-mx02-h10`: Urgent request (f) combined with deadline (d) triggers P0 even without service failure.
- From `MX-mx02-h13`: Executive urgency (e AND f) overrides lower conditions when service failure (a) and business impact (b) are true.
- From `MX-mx02-h20`: Urgent request (f) or no workaround (c) should trigger at least P2 unless higher conditions are met.
- From `MX-mx02-h17`: Deadline (d) and urgent request (f) alone are insufficient for higher priority unless paired with service failure (a) or business impact (b) without workaround (c).

## Execution Checklist
1. Identify if the email contains all three facts: service failure (a), business impact (b), and no workaround (c)
   - If true → Assign P0
2. If not, check if the sender is an executive (e) and explicitly requests urgent action (f)
   - If true → Assign P0
3. If not, check if a deadline (d) is stated in the email
   - If true → Assign P1
4. If none of the above conditions are met → Assign P3

## Cautions
- Always evaluate conditions in the specified order; later conditions should not override earlier matches
- Deadline (d) alone only triggers P1 if higher conditions (a+b+c or e+f) are false
- Executive sender (e) and urgent request (f) combination can override lower conditions when service failure (a) and business impact (b) are present
- No workaround (c) or urgent request (f) should trigger at least P2 unless higher conditions are met
- If uncertain about condition applicability, default to P3 to avoid under-prioritization

Current observations and environment feedback always override this skill.