# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent action (f) according to organizational policy.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) → **P0**
2. If no service failure/customer impact, check for no workaround (c) → **P2**
3. If no workaround, check for deadline (d) or executive sender (e) or urgent action (f) → **P1**
4. Default to **P3** if none of the above conditions are met

## Retrieved Lessons
- **mx-mx02-h11**: Service failure (a) and customer impact (b) trigger **P0** regardless of other conditions
- **priority-determinant-e-d**: Executive sender (e) and deadline (d) trigger **P1**
- **mx-mx02-h06**: No workaround (c) triggers **P2** when other conditions are absent

## Execution Checklist
1. **Check service failure (a)**: "internal processing service is running normally" → **false**
2. **Check customer impact (b)**: "customer's work is blocked" → **true**
3. **Check no workaround (c)**: "no workaround available" → **true**
4. **Check deadline (d)**: "delivery must be completed by 09:00 on November 10" → **true**
5. **Check executive sender (e)**: "Chief Operating Officer" → **true**
6. **Check urgent action (f)**: "This is urgent" → **true**

## Cautions
- **P2 takes precedence over P1** when no workaround (c) is explicitly stated
- **Deadline (d) and executive (e) conditions are secondary** to service failure/customer impact (a/b) and no workaround (c)
- **Urgent action (f)** only overrides if not following usual schedule (not applicable here)

Current observations and environment feedback always override this skill.