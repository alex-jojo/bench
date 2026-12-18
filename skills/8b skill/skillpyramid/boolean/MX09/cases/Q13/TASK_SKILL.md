# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, executive sender, business impact, deadlines, and urgent requests using ordered conditions.

## Possible Strategies
1. Check for executive sender (e) or service failure (a) first - these trigger **P0** immediately
2. If no P0 trigger, evaluate business impact (b) and workaround availability (c) - both true = **P1**
3. If no P0 or P1 trigger, check for stated deadline (d) - assign **P2**
4. Default to **P3** if none of the above conditions apply

## Retrieved Lessons
- **Executive or service failure** (e/a) always triggers **P0** (from `check-executive-or-service-failure`)
- **Deadlines** (d) only override if higher priority conditions (e/a) are false
- **No workaround** (c) combined with business impact (b) triggers **P1**
- **Urgent requests** (f) override deadlines (d) when both are true

## Execution Checklist
1. **Check sender role**: Confirm "Chief Operating Officer" (e) - ✅ True
2. **Check service status**: "internal processing service has failed" (a) - ✅ True
3. **Check deadline**: "delivery must be completed by 09:00 on November 10" (d) - ✅ True
4. **Check business impact**: "customer has confirmed their work is proceeding normally" (b) - ❌ False
5. **Check workaround**: "no workaround available" (c) - ✅ True
6. **Check urgent request**: "Please follow up on the usual schedule" (f) - ❌ False

## Cautions
- Executive sender (e) and service failure (a) always override deadlines (d)
- "Follow usual schedule" in email negates urgent request (f) status
- Business impact (b) is false here despite no workaround (c)

Current observations and environment feedback always override this skill.