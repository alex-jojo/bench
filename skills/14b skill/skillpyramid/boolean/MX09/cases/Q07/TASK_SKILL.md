# Email Priority Assignment via Hierarchical Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if sender is an executive (e) → P0
2. Check if service failure (a) AND business impact (b) AND no workaround (c) → P0
3. Check if business impact (b) AND deadline (d) → P1
4. Check if deadline (d) OR urgent request (f) → P2
5. Default to P3 if none apply

## Retrieved Lessons
- From `MX-mx09-h04`: When f (urgent request) is true but a/b are false, prioritize P2
- From `MX-mx09-h20`: a/b/c combination overrides deadlines and sender role for P0
- From `MX-mx09-h12`: Executive sender (e) with deadline (d) but no urgency request (f) may warrant P1

## Execution Checklist
1. Parse email for:
   - Service failure (a)
   - Business impact (b)
   - No workaround (c)
   - Deadline stated (d)
   - Executive sender (e)
   - Urgent request (f)
2. Evaluate conditions in strict sequence:
   - If e is true → P0
   - If (a AND b AND c) is true → P0
   - If (b AND d) is true → P1
   - If (d OR f) is true → P2
   - Else → P3
3. Confirm no higher priority condition was triggered before reaching the default

## Cautions
- Must evaluate conditions in exact sequence (e → a+b+c → b+d → d/f)
- Default to P3 only when all conditions are false
- Priority levels are strictly determined by the first true condition
- Sender role (e) and urgency request (f) do not override a/b/c combination

Current observations and environment feedback always override this skill.