# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify email urgency by evaluating service failures, customer impact, deadlines, and urgent requests through a structured condition-evaluation framework.

## Possible Strategies
1. Check if the sender explicitly requests urgent action (f)
2. If both deadline (d) and urgent request (f) are present, assign P1 per organizational policy
3. Otherwise, evaluate service failure (a), business impact (b), and executive sender (e) in sequence
4. Default to P3 if no conditions are met

## Retrieved Lessons
- When an executive (e) sends an email with an explicit urgent request (f), prioritize P0
- If both deadline (d) and urgent request (f) are present, assign P1 regardless of other factors
- Service failure (a) takes precedence over business impact (b) and deadline (d) when evaluated first
- No workaround (c) combined with business impact (b) elevates priority to P1

## Execution Checklist
- Check if email contains explicit urgent request (f): "This is urgent. Please act immediately" → **True**
- Verify deadline existence (d): "delivery must be completed by 09:00 on November 10" → **True**
- Confirm executive sender status (e): "Chief Operating Officer" → **True**
- Assess service failure (a): "internal processing service has failed" → **True**
- Evaluate business impact (b): "customer's work is blocked" → **True**
- Check for no workaround (c): "workaround is available" → **False**

## Cautions
- Prioritize P1 when both deadline (d) and urgent request (f) are present
- Executive sender (e) and urgent request (f) override other conditions when true
- Service failure (a) takes precedence over business impact (b) and deadline (d) in the evaluation sequence
- Always verify all six conditions before finalizing priority

Current observations and environment feedback always override this skill.