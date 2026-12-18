# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and sender authority using ordered conditions.

## Possible Strategies
1. Check for service failure (a) and customer impact (b) first
2. Evaluate deadlines (d) if no higher priority conditions
3. Consider executive sender (e) or urgent request (f) if lower priority conditions
4. Default to P3 if none apply

## Retrieved Lessons
- Priority is determined by the first true condition in this order: 
  1. (Service failure AND customer impact) OR no workaround → P0
  2. Deadline → P1
  3. Executive sender OR urgent request → P2
- Workaround availability (c) only matters if no higher priority conditions are met
- Deadlines (d) alone trigger P1 unless overridden by service failure (a) or executive urgency (e/f)

## Execution Checklist
1. **Check Condition 1**: 
   - Is there a service failure (a)? ✅ "internal processing service has failed"
   - Is customer work blocked (b)? ✅ "customer has confirmed that their work is blocked"
   - Is there no workaround (c)? ❌ "workaround is available"
   - **Result**: (a AND b) is true → **P0**

2. **Check Condition 2** (only if Condition 1 fails): 
   - Is there a deadline (d)? ✅ "delivery must be completed by 09:00 on November 10"
   - **Result**: Would trigger **P1** if Condition 1 failed

3. **Check Condition 3** (only if Conditions 1-2 fail): 
   - Is sender an executive (e)? ✅ "Chief Operating Officer"
   - Is there urgent request (f)? ✅ "This is urgent. Please act immediately"
   - **Result**: Would trigger **P2** if prior conditions failed

## Cautions
- Service failure (a) and customer impact (b) always override other conditions
- Deadline (d) alone triggers P1 unless service failure (a) is present
- Executive sender (e) and urgent request (f) only matter if no higher priority conditions apply
- Workaround availability (c) is only relevant if no higher priority conditions are met

Current observations and environment feedback always override this skill.