# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating conditions for service failures, deadlines, executive involvement, business impact, and workarounds according to a predefined hierarchy.

## Possible Strategies
1. Check for P0: Service failure (a), business impact (b), no workaround (c), and deadline (d) all true
2. Check for P1: Executive sender (e), deadline (d), or urgent request (f) true
3. Check for P1: Business impact (b) and no workaround (c) true
4. Check for P0: Urgent request (f) true
5. Check for P1: No workaround (c) and deadline (d) true
6. Check for P1: Business impact (b) true
7. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-hierarchy-evaluation**: Sequential condition evaluation framework where higher-priority conditions override lower ones
- **priority-evaluation-framework**: Hierarchical priority determination with strict evaluation order
- **MX-mx07-h12**: Explicit urgency (f) overrides default assumptions when customer work is blocked (b)

## Execution Checklist
1. Identify if service failure (a) is reported
2. Confirm if customer's business is affected (b)
3. Check if workaround is available (c)
4. Verify if deadline is stated (d)
5. Determine if sender is executive (e)
6. Check for explicit urgency request (f)
7. Evaluate conditions in strict sequence:
   - If a AND b AND c AND d → P0
   - If e OR d OR f → P1
   - If b AND c → P1
   - If f → P0
   - If c AND d → P1
   - If b → P1
   - Default to P3

## Cautions
- Must strictly follow condition evaluation order; higher conditions override lower ones
- Executive status (e) only influences priority when combined with urgency (f) or deadlines (d)
- Explicit urgency (f) overrides lower-priority conditions unless constrained by sender directives
- Deadlines (d) are always counted but may be overridden by higher conditions

Current observations and environment feedback always override this skill.