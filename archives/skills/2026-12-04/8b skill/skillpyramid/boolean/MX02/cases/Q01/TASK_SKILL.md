# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on sender role, deadlines, customer impact, and urgent action using structured evaluation conditions.

## Possible Strategies
1. Check if sender is executive (e) or deadline (d) present using priority-determinant-e-d
2. If no executive/deadline, evaluate service failure (a) and customer impact (b) for P0
3. If no service failure, check for deadline (d), executive (e), or urgent request (f) for P1
4. If no such conditions, check for no workaround (c) for P2
5. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- Priority-determinant-e-d: Executive senders (e) and deadlines (d) trigger P1, with both triggering P0
- mx-mx02-h11: Service failure (a) + customer impact (b) override all other conditions for P0
- mx-mx02-h05: Deadline (d) + urgent request (f) override for P2
- mx-mx02-h06: Customer impact (b) + no workaround (c) trigger P2

## Execution Checklist
- Check sender role: "Chief Operating Officer" → e = true
- Check for deadline: "delivery must be completed by 09:00 on November 10" → d = true
- Check customer impact: "customer has confirmed that their work is blocked" → b = true
- Check urgent request: "Please follow up on the usual schedule" → f = false
- Check service failure: "internal processing service is running normally" → a = false
- Check workaround: "workaround is available" → c = false

## Cautions
- Prioritize executive (e) and deadline (d) conditions first
- Verify that "follow up on usual schedule" indicates no urgent request (f)
- Confirm service status ("running normally") negates service failure (a)
- Ensure customer impact (b) is evaluated only if a is false
- Default to P3 only if all conditions (e, d, a, b, f, c) are false

Current observations and environment feedback always override this skill.