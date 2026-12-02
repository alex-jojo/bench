# Email Priority Assessor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and executive sender status using organizational policy.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) - both true → **P0**
2. If no workaround (c) → **P2**
3. If deadline (d) is present → **P1**
4. If sender is executive (e) or urgent request (f) → **P1**
5. Default → **P3**

## Retrieved Lessons
- **mx-mx02-h11**: Prioritize **P0** when both service failure (a) and customer impact (b) are explicitly confirmed, overriding deadlines (d), executives (e), and urgent requests (f).
- **priority-determinant-e-d**: Evaluate executive senders (e) and deadlines (d) as secondary factors after service failure/customer impact.
- **mx-mx02-h06**: Use service failure (a), customer impact (b), and no workaround (c) as primary indicators.

## Execution Checklist
- **Check service failure (a)**: "internal processing service has failed" → ✅ True
- **Check customer impact (b)**: "customer has confirmed their work is blocked" → ✅ True
- **Check no workaround (c)**: "currently no workaround available" → ✅ True
- **Check deadline (d)**: "delivery must be completed by 09:00 on November 10" → ✅ True
- **Check executive sender (e)**: "sender is Project Specialist" → ❌ False
- **Check urgent request (f)**: "Please follow up on the usual schedule" → ❌ False

## Cautions
- Assumes email content accurately reflects service status and customer impact.
- Deadline (d) is secondary to service failure/customer impact (a+b).
- "Follow usual schedule" implies no urgent request (f) despite deadline.

Current observations and environment feedback always override this skill.