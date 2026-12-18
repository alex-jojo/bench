# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, executive sender, business impact, deadlines, and urgent requests using organizational policy.

## Possible Strategies
1. Check for executive sender (e) or service failure (a) - assign P0 if true
2. Evaluate business impact (b) and no workaround (c) - assign P1 if true
3. Check for explicit deadlines (d) - assign P2 if true
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **executive-or-service-failure-p0**: Executive senders (e) or service failures (a) trigger P0 priority
- **mx-mx09-h02**: Executive/service failure conditions take precedence over all other factors
- **check-executive-or-service-failure**: Verify sender role and service status for P0 trigger

## Execution Checklist
1. **Check sender role** - Confirm "Chief Operating Officer" (e)
2. **Verify service failure** - Confirm "internal processing service has failed" (a)
3. **Evaluate business impact** - Confirm "customer's work is blocked" (b)
4. **Check for workaround** - Confirm "no workaround available" (c)
5. **Identify deadlines** - Confirm "delivery must be completed by 09:00 on November 10" (d)
6. **Check urgent requests** - Confirm "This is urgent. Please act immediately" (f)

## Cautions
- Executive status (e) and service failure (a) override all other conditions
- Deadline (d) and urgent request (f) are secondary to e/a
- Business impact (b) and no workaround (c) only trigger P1 when e/a are false
- Always verify sender role and service status first in the evaluation sequence

Current observations and environment feedback always override this skill.