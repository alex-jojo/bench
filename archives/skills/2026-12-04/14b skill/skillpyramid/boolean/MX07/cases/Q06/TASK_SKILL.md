# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating conditions for service failures, business impact, deadlines, and urgency signals according to organizational policy.

## Possible Strategies
1. Check if service failure (a), business impact (b), no workaround (c), and deadline (d) are all true → assign P0
2. Check if executive sender (e), deadline (d), or urgent request (f) is true → assign P1
3. Check if business impact (b) and no workaround (c) are true → assign P1
4. Check if urgent request (f) is true → assign P0
5. Check if no workaround (c) and deadline (d) are true → assign P1
6. Check if business impact (b) is true → assign P1
7. If none apply, assign default P3

## Retrieved Lessons
- From `email-priority-hierarchy-evaluation`: Conditions must be evaluated in strict sequence with higher-priority conditions overriding lower ones
- From `priority-evaluation-framework`: Service failure (a) and business impact (b) are critical factors for P0 classification
- From `MX-mx07-h10`: Business impact (b) alone justifies P1 regardless of workaround availability or deadlines

## Execution Checklist
1. Parse email content to identify truth values for conditions a-f:
   - a: Service failure (explicit statement about failed service)
   - b: Business impact (customer work is blocked/affected)
   - c: No workaround (explicit statement about lack of workaround)
   - d: Deadline (explicit mention of deadline)
   - e: Executive sender (sender role is executive)
   - f: Urgent request (explicit request for urgent/immediate action)

2. Evaluate conditions in strict sequence:
   - If (a AND b AND c AND d) → assign P0
   - If (e OR d OR f) → assign P1
   - If (b AND c) → assign P1
   - If f → assign P0
   - If (c AND d) → assign P1
   - If b → assign P1
   - If none apply → assign P3

## Cautions
- Conditions must be evaluated in strict sequence; higher conditions override lower ones
- Executive status (e) only influences priority when combined with urgency (f) or deadlines (d)
- Explicit urgency (f) overrides lower-priority conditions unless constrained by sender directives
- Deadlines (d) are always counted but may be overridden by higher conditions
- Business impact (b) alone justifies P1 regardless of other factors

Current observations and environment feedback always override this skill.