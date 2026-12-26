# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, and executive/deadline conditions.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) - both true → **P0**
2. If no service failure or customer impact, check for no workaround (c) → **P2**
3. If none of the above, evaluate executive sender (e) or deadline (d) → **P1** or **P3**
4. Default to **P3** if no conditions met

## Retrieved Lessons
- **mx-mx02-h06**: Service failure (a) and customer impact (b) together trigger **P0**
- **priority-determinant-e-d**: Executive sender (e) or deadline (d) set **P1** if no overriding conditions
- **mx-mx02-h16**: Explicit "no workaround" (c) overrides all other conditions to **P2**

## Execution Checklist
- **Check service failure**: "internal processing service has failed" → ✅ True
- **Check customer impact**: "customer's work is blocked" → ✅ True
- **Check no workaround**: "no workaround available" → ✅ True
- **Check deadline**: "no delivery date or completion deadline" → ❌ False
- **Check executive sender**: "Chief Operating Officer" → ✅ True
- **Check urgent request**: "follow up on the usual schedule" → ❌ False

## Cautions
- Prioritizes service failure (a) and customer impact (b) over executive sender (e) per organizational policy
- Assumes "no workaround" (c) is explicitly stated for **P2** override
- "Follow usual schedule" does not constitute urgent request (f)
- Default to **P3** only if all conditions (a, b, c, d, e, f) are false

Current observations and environment feedback always override this skill.