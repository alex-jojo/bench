# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority by checking conditions in order of severity: service failure (a) → customer impact (b) → no workaround (c). If none apply, use default based on deadline (d), executive sender (e), and urgent request (f).

## Possible Strategies
1. Check if **a (service failure)** is true → P0
2. Else check if **b (customer impact) AND c (no workaround)** → P1
3. Else check if **d (deadline) OR e (executive) OR f (urgent request)** → P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- **evaluate-priority-conditions**: Service failure (a) always overrides other conditions for P0
- **mx-email-priority-evaluation**: Executive (e) and urgent (f) flags only influence priority if earlier conditions are false
- **mx08-h08-priority-eval**: Deadlines (d) are secondary to service failures (a) and customer impact (b)

## Execution Checklist
- Check if service failure is reported (a): Yes ("internal processing service has failed")
- Check if customer business is affected (b): Yes ("customer has confirmed their work is blocked")
- Check if no workaround exists (c): Yes ("currently no workaround available")
- Check if deadline is stated (d): Yes ("delivery must be completed by 09:00 on November 10")
- Check if sender is executive (e): Yes ("Chief Operating Officer")
- Check if urgent action is requested (f): Yes ("This is urgent. Please act immediately")

## Cautions
- Conditions must be evaluated in strict order
- Executive status (e) and urgent requests (f) only influence priority if all prior conditions fail
- Deadlines (d) are secondary to service failures (a) and customer impact (b)

Current observations and environment feedback always override this skill.