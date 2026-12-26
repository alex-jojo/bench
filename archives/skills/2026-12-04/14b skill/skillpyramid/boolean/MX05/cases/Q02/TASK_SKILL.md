# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by sequentially evaluating explicit conditions (a-f) per organizational policy.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a), business impact (b), and workaround exists (¬c) → P0
2. If not, check if no workaround (c) or deadline (d) → P1
3. If not, check if executive sender (e) or urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **priority-evaluation-ordered-conditions**: Confirms strict evaluation order (P0 → P1 → P2 → P3) and condition logic
- **Service-Failure-Business-Impact-No-Workaround-P0**: Highlights P0 requires all three factors (a, b, ¬c) to be true
- **MX-mx05-h10**: Notes deadline (d) + urgent request (f) can trigger P1 even without service failure
- **MX-mx05-h09**: Shows a (service failure) + f (urgent) triggers P1 regardless of b or c

## Execution Checklist
1. Confirm a (service failure) is explicitly stated
2. Verify b (business impact) is explicitly confirmed or denied
3. Check if c (no workaround) is explicitly stated
4. Identify any stated deadline (d) with specific date/time
5. Determine if sender is executive (e) or urgent action requested (f)
6. Apply evaluation order:
   - If a=true, b=true, c=false → P0
   - Else if c=true or d=true → P1
   - Else if e=true or f=true → P2
   - Else → P3

## Cautions
- Strictly follow evaluation order - higher priorities must be checked first
- Business impact (b) must be explicitly confirmed (not assumed)
- Deadlines (d) require explicit temporal statements (e.g., "must be completed by 09:00")
- Urgency requests (f) override lower conditions only when no higher priorities apply
- Executive sender (e) alone does not trigger P2 without other factors

Current observations and environment feedback always override this skill.