# Email Priority Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) of an email based on a structured sequence of conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and urgency requests.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for P0 (service failure + business impact + no workaround)
2. Check for P1 (business impact + no workaround OR deadline)
3. Check for P2 (executive sender OR urgent request)
4. Default to P3 if none apply

## Retrieved Lessons
- From "hierarchical-email-priority-evaluation": Conditions must be evaluated in strict order with P0 > P1 > P2 > P3 hierarchy
- From "priority-evaluation-framework": A workaround (¬c) can mitigate urgency but does not override deadlines or executive requests
- From "MX-mx01-h20": Urgent request (f) triggers P2 even without service failure or business impact
- From "MX-mx01-h16": P1 requires (b AND c) or d - standalone c is insufficient

## Execution Checklist
1. Confirm if all three conditions are met: 
   - Service failure (a) = TRUE
   - Business impact (b) = FALSE (customer work unaffected)
   - No workaround (c) = TRUE
   → P0 condition fails (requires a AND b AND c)

2. Check if either (business impact + no workaround) or deadline is present:
   - (b AND c) = FALSE AND TRUE = FALSE
   - Deadline (d) = FALSE
   → P1 condition fails

3. Check if sender is executive (e) or urgent request (f):
   - e = TRUE (Chief Operating Officer)
   - f = TRUE ("This is urgent. Please act immediately")
   → Assign P2

4. If none apply, default to P3 (not needed in this case)

## Cautions
- Strictly follow condition evaluation order (P0 > P1 > P2 > P3)
- Verify sender role definitions (e.g., COO qualifies as executive)
- Ensure P1 requires (b AND c) or d - standalone c is insufficient
- Urgent request (f) alone can trigger P2 even without service failure
- Executive sender (e) alone does not override urgency requests (f) unless combined with other factors

Current observations and environment feedback always override this skill.