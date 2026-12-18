# Priority Evaluation Based on Ordered Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using service failure, customer impact, deadlines, executive sender, and urgent requests as defined by organizational policy.

## Possible Strategies
1. Evaluate conditions in this order: 
   - **Condition 1**: (Service failure AND customer impact) OR no workaround → P0
   - **Condition 2**: Deadline stated → P1
   - **Condition 3**: Executive sender OR urgent request → P2
2. Default to P3 if all conditions are false

## Retrieved Lessons
- **Condition 1** (service failure + customer impact or no workaround) always overrides other conditions. 
- **Condition 2** (deadline) overrides **Condition 3** (executive/urgent) if both are true.
- **Condition 3** (executive/urgent) is only evaluated if prior conditions are false.
- **Default (P3)** applies only when all conditions are false.

## Execution Checklist
1. **Check Condition 1**: 
   - Is service failure reported (a)? ✅ Yes
   - Is customer business affected (b)? ❌ No
   - Is no workaround available (c)? ❌ No
   - **Result**: (True AND False) OR False → False

2. **Check Condition 2**: 
   - Is a deadline explicitly stated (d)? ❌ No
   - **Result**: False

3. **Check Condition 3**: 
   - Is sender an executive (e)? ✅ Yes
   - Is urgent action requested (f)? ❌ No
   - **Result**: True OR False → True

4. **Assign Priority**: 
   - First true condition is **Condition 3** → **P2**

## Cautions
- Executive sender (e) alone triggers P2 even without urgent requests (f).
- Always verify condition order: Condition 1 > Condition 2 > Condition 3.
- Service failure (a) with no customer impact (b) does not trigger P0 unless combined with no workaround (c).

Current observations and environment feedback always override this skill.