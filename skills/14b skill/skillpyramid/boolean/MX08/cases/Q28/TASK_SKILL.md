# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by sequentially evaluating conditions involving service failures, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate three ordered conditions (a, b, c) in sequence, then apply default if none match. Each condition combines facts using AND/OR logic. Priority is determined by the first true condition, with P0 being highest urgency.

## Retrieved Lessons
- **email-priority-evaluation-framework**: Hierarchical condition evaluation structure where P0 takes precedence over all other conditions.
- **MX-mx08-h20**: Service failure (a) and workaround (c) detection patterns, emphasizing that P0 requires a AND b AND c.
- **MX-mx08-h05**: Default to P3 when service failure (a) and business impact (b) are false, even with deadlines or urgency requests.

## Execution Checklist
1. **Check Condition a (Service Failure)**: Confirm if the email reports a service failure.  
   - In this case: ✅ "internal processing service has failed"

2. **Check Condition b (Business Impact)**: Verify if the customer's business is affected.  
   - In this case: ❌ "customer's work is proceeding normally and is unaffected"

3. **Check Condition c (No Workaround)**: Determine if no workaround is available.  
   - In this case: ❌ "workaround is available"

4. **Check Condition d (Deadline)**: Identify if a deadline is stated.  
   - In this case: ❌ "no delivery date or completion deadline"

5. **Check Condition e (Executive Sender)**: Confirm if the sender is an executive.  
   - In this case: ❌ "Project Specialist" (not an executive)

6. **Check Condition f (Urgent Request)**: Detect if the sender explicitly asks for urgent action.  
   - In this case: ❌ "follow up on the usual schedule"

7. **Apply Priority Rules**:
   - **P0**: Requires a AND b AND c (all true) → ❌ b is false
   - **P1/P2**: Requires d OR e OR f with combinations (none apply here)
   - **Default (P3)**: If none of the above conditions apply → ✅

## Cautions
- Strictly follow condition evaluation order (a → b → c → d → e → f).
- Deadlines (d) apply to any stated date, regardless of proximity.
- Executive sender (e) is role-specific (e.g., "executive" title, not "specialist").
- Urgency request (f) overrides schedule adherence but requires explicit wording.

Current observations and environment feedback always override this skill.