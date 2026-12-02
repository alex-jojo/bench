# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failures, business impact, deadlines, executive involvement, urgent requests, and workaround availability according to organizational policy.

## Possible Strategies
1. Check for explicit urgent request (f) - highest priority
2. Evaluate deadline (d) or executive sender (e) combination
3. Assess service failure (a), business impact (b), and workaround availability (c)
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Use ordered condition checking: urgent request (f) > deadline/executive (d/e) > service impact (a/b/c)
- Executive sender (e) only impacts priority when combined with deadline (d)
- No workaround (c) alone does not override urgent request (f)
- Deadline (d) is a separate condition from executive sender (e)

## Execution Checklist
- Check if sender explicitly requests urgent action (f): "This is urgent. Please act immediately" → **True**
- Verify deadline (d): "delivery must be completed by 09:00 on November 10" → **True**
- Confirm executive sender (e): "Chief Operating Officer" → **True**
- Assess service failure (a): "internal processing service has failed" → **True**
- Determine business impact (b): "customer's work is proceeding normally" → **False**
- Check workaround availability (c): "no workaround available" → **True**

## Cautions
- Conditions must be evaluated in strict order (f → d/e → a/b/c)
- Executive sender (e) only impacts priority when combined with deadline (d)
- Deadline (d) is a separate condition from executive sender (e)
- No workaround (c) alone does not override urgent request (f)

Current observations and environment feedback always override this skill.