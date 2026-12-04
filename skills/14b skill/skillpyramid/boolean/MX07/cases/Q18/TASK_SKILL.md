# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of conditions (a-f) as defined by organizational policy.

## Possible Strategies
Evaluate conditions in strict sequence:
1. Check for P0: a (service failure) AND b (business impact) AND c (no workaround) AND d (deadline)
2. Check for P1: e (executive sender) OR d (deadline) OR f (urgent request)
3. Check for P1: b (business impact) AND c (no workaround)
4. Check for P0: f (urgent request)
5. Check for P1: c (no workaround) AND d (deadline)
6. Check for P1: b (business impact)
7. Default to P3

## Retrieved Lessons
- From `email-priority-hierarchy-evaluation`: Conditions must be evaluated in strict sequence with higher-priority conditions overriding lower ones.
- From `priority-evaluation-framework`: Deadlines (d) are always counted but may be overridden by higher conditions.
- From `MX-mx07-h12`: When f (urgent request) is true and b (business impact) is true, even with c (workaround) false and d (deadline) false, priority should be P2. However, this case has f = false.

## Execution Checklist
1. **Identify conditions**:
   - a: Service failure (true)
   - b: Business impact (true)
   - c: No workaround (false)
   - d: Deadline stated (true)
   - e: Executive sender (false)
   - f: Urgent request (false)
2. **Apply condition checks in order**:
   - Condition 1 (P0): a AND b AND c AND d → false (c is false)
   - Condition 2 (P1): e OR d OR f → true (d is true)
   - Stop at first true condition (P1)

## Cautions
- Strictly follow condition evaluation order. Higher conditions override lower ones.
- Deadline proximity does not affect condition validity; any stated deadline counts.
- Executive status (e) only influences priority when combined with urgency (f) or deadlines (d).

Current observations and environment feedback always override this skill.