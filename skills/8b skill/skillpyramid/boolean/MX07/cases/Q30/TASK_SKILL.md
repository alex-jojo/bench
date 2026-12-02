# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, urgency, and executive sender status.

## Possible Strategies
1. Check for explicit urgent request (f) or deadline (d) first
2. Evaluate service failure (a) and business impact (b) as secondary conditions
3. Consider executive sender (e) and no workaround (c) as tertiary factors

## Retrieved Lessons
- When an email explicitly requests urgent or immediate action (f), prioritize as **P0** regardless of other conditions (MX-mx07-h20)
- Service failure (a) combined with business impact (b) or no workaround (c) triggers **P0** (MX-mx07-h16)
- Deadline (d) or executive sender (e) influence priority when other conditions are met (MX-mx07-h13)

## Execution Checklist
1. **Check for explicit urgency**: Does the email contain "urgent" or "immediate" requests? (f)
   - If yes → **P0**
2. **Check for service failure**: Is there a confirmed service failure? (a)
   - If yes → **P0**
3. **Check for business impact**: Is the customer's work blocked? (b)
   - If yes → **P0**
4. **Check for deadline**: Is there a stated completion date? (d)
   - If yes → **P1**
5. **Check for executive sender**: Is the sender an executive? (e)
   - If yes → **P2**
6. **Check for no workaround**: Is there no available workaround? (c)
   - If yes → **P2**
7. **Default**: If none of the above apply → **P3**

## Cautions
- Executive sender (e) and deadlines (d) are secondary to explicit urgency (f)
- Workarounds (c) reduce urgency but don't override service failure (a)
- Service failure (a) is highest priority when true
- Always verify urgency explicitly stated (f) or near deadlines (d) before defaulting to lower priorities

Current observations and environment feedback always override this skill.