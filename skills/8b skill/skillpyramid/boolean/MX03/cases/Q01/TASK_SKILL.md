# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failures, customer impact, deadlines, and sender authority against organizational policies.

## Possible Strategies
1. **Condition 1**: Check if `(a AND b) OR c` is true (service failure + customer impact, or no workaround). 
   - **Priority**: P0 (if true)
2. **Condition 2**: Check if `d` is true (deadline). 
   - **Priority**: P1 (if true)
3. **Condition 3**: Check if `e AND f` is true (executive sender + urgent request). 
   - **Priority**: P2 (if true)
4. **Default**: If all conditions are false, assign **P3**.

## Retrieved Lessons
- **No workaround (c)** triggers P0, but this email states a workaround is available (c = false). 
- **Deadline (d)** explicitly mentioned (delivery by 09:00 on November 10) triggers P1. 
- **Executive sender (e)** is true, but **no urgent request (f)** is stated (usual schedule requested). 
- **Service failure (a)** is false (internal service is normal), and **customer impact (b)** is true (work blocked), but condition 1 fails due to c being false.

## Execution Checklist
1. **Check Condition 1**: 
   - Is there a service failure (a)? **No** (service is normal).
   - Is customer business affected (b)? **Yes** (work blocked).
   - Is no workaround available (c)? **No** (workaround exists).
   - **Result**: `(a AND b) OR c` = **false**.
2. **Check Condition 2**: 
   - Is there a stated deadline (d)? **Yes** (delivery by 09:00 Nov 10).
   - **Result**: `d` = **true** → **P1**.
3. **Check Condition 3**: 
   - Is sender an executive (e)? **Yes** (COO).
   - Is urgent action requested (f)? **No** (usual schedule requested).
   - **Result**: `e AND f` = **false**.
4. **Default**: All conditions false → **P3** (but Condition 2 already triggered P1).

## Cautions
- **Deadline (d)** overrides business impact (b) but not service failure (a) if conditions conflict.
- **Executive sender (e)** alone does not elevate priority without an urgent request (f).
- **Deadline (d)** is the only condition met, so **P1** is correct.

Current observations and environment feedback always override this skill.