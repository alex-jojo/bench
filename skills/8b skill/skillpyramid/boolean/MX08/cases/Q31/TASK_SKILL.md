# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender authority using ordered conditions.

## Possible Strategies
1. Check for service failure (a) or urgent request (f) first
2. Evaluate deadline (d) or business impact (b) next
3. Confirm workaround availability (c) last
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **Condition hierarchy**: Service failure/urgent request (P0) > Deadline (P1) > Executive/urgent (P2) > Default (P3)
- **Deadline priority**: A stated deadline (d) alone triggers P1 unless overridden by higher-priority conditions
- **Customer impact**: Blocked customer work (b) elevates priority but requires service failure (a) for P0
- **Workaround availability**: No workaround (c) affects P2 but not P0/P1

## Execution Checklist
1. **Check Condition 1**: Is (service failure AND customer impact) OR no workaround? 
   - Service failure (a): False (service is normal)
   - Customer impact (b): True (customer work blocked)
   - No workaround (c): False (workaround available)
   - **Result**: Condition 1 false

2. **Check Condition 2**: Is there a stated deadline (d)? 
   - Deadline (d): True (delivery by 09:00 Nov 10)
   - **Result**: Condition 2 true → Assign **P1**

3. **Check Condition 3**: Is sender executive (e) or urgent request (f)? 
   - Executive (e): False (Project Specialist)
   - Urgent request (f): False (usual schedule requested)
   - **Result**: Condition 3 false

## Cautions
- Prioritize conditions in strict order: a/b/c > d > e/f
- Deadline (d) alone triggers P1 unless service failure (a) is confirmed
- Customer impact (b) requires service failure (a) for P0
- Always verify all six facts before finalizing priority

Current observations and environment feedback always override this skill.