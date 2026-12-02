# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority by checking conditions in order: service failure with customer impact or no workaround → deadline → executive/urgent request. Default to P3 if none apply.

## Possible Strategies
1. Check if **a (service failure)** is true → P0
2. If not, check if **b (customer impact) AND c (no workaround)** → P1
3. If not, check if **d (deadline) OR e (executive) OR f (urgent request)** → P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- **evaluate-priority-conditions**: Service failure (a) always overrides other conditions for P0
- **mx08-h08-priority-eval**: Deadline (d) and urgency (f) are secondary to service failures (a) and customer impact (b)
- **mx-email-priority-evaluation**: Executive (e) and urgent (f) flags only influence priority if earlier conditions are false

## Execution Checklist
- **Check for service failure (a)**: "internal processing service has failed" → ✅ True
- **Check for customer impact (b) AND no workaround (c)**: "customer's work is blocked" and "no workaround available" → ✅ True (but a already triggers P0)
- **Check for deadline (d) OR executive (e) OR urgent (f)**: "delivery must be completed by 09:00" and "This is urgent" → ✅ True (but a already triggers P0)
- **Default to P3**: Not needed since a is true

## Cautions
- Service failure (a) takes precedence over all other conditions
- Executive (e) and urgent (f) flags only influence priority if earlier conditions are false
- Deadlines (d) are secondary to service failures (a) and customer impact (b)

Current observations and environment feedback always override this skill.