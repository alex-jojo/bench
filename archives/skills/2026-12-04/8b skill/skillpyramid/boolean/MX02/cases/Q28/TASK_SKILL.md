# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, and urgent action conditions using organizational policy.

## Possible Strategies
1. Check for service failure (a) - triggers P0
2. If no service failure, check for customer impact (b) and no workaround (c) - triggers P1
3. If neither, check for deadline (d), executive sender (e), or urgent request (f) - triggers P2
4. Default to P3 if none apply

## Retrieved Lessons
- Priority is determined by the first true condition in this order: service failure (P0), customer impact + no workaround (P1), deadline/executive/urgent (P2)
- Service failure (a) takes precedence over other factors
- Deadline (d), executive (e), and urgent request (f) are evaluated together for P2
- No workaround (c) alone does not trigger P2 without customer impact (b)

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **P0**
2. **Check customer impact (b) and no workaround (c)**: "customer work unaffected" (b false) and "workaround available" (c false) → skip
3. **Check deadline (d), executive (e), or urgent request (f)**: "no deadline", "not executive", "follow usual schedule" (f false) → skip
4. **Default**: No conditions met → **P3**

## Cautions
- Assumes explicit service failure confirmation (a) is sufficient for P0
- May misclassify if email lacks clear service status or customer impact details
- Prioritizes service failure (a) over other conditions even if customer impact (b) is present
- Requires careful verification of "follow usual schedule" to confirm absence of urgent request (f)

Current observations and environment feedback always override this skill.