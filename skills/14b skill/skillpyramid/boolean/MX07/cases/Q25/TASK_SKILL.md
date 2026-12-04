# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating explicit conditions in a strict hierarchical order, following the organization's policy.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for service failure + business impact + no workaround + deadline (P0)
2. Check for executive sender + deadline + urgent request (P1)
3. Check for business impact + no workaround (P1)
4. Check for urgent request (P0)
5. Check for no workaround + deadline (P1)
6. Check for business impact (P1)
7. Default to P3

## Retrieved Lessons
- **email-priority-hierarchy-evaluation**: Conditions must be evaluated in strict sequence, with higher-priority conditions overriding lower ones.
- **priority-evaluation-framework**: A service failure (a) combined with business impact (b), no workaround (c), and a deadline (d) triggers P0.
- **MX-mx07-h12**: Urgent requests (f) override default assumptions when business impact (b) is present.

## Execution Checklist
1. **Identify facts**: 
   - a: Service failure (true)
   - b: Business impact (true)
   - c: No workaround (true)
   - d: Deadline stated (true)
   - e: Executive sender (false)
   - f: Urgent request (false)
2. **Apply condition checks in order**:
   - Condition 1: (a AND b AND c AND d) → Assign **P0**
   - Remaining conditions are not evaluated as the first condition is true

## Cautions
- Strictly follow the evaluation sequence; higher-priority conditions override lower ones.
- Executive status (e) only influences priority when combined with urgency (f) or deadlines (d).
- Explicit urgency (f) overrides lower-priority conditions unless constrained by sender directives.
- Deadlines (d) are always counted but may be overridden by higher conditions.

Current observations and environment feedback always override this skill.