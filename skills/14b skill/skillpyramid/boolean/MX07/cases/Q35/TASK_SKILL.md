# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using hierarchical condition checks for service failures, deadlines, executive urgency, and business impact.

## Possible Strategies
Evaluate three ordered conditions in sequence:
1. Check for service failure + business impact + no workaround + deadline → P0
2. Check for executive sender/urgent request/deadline → P1
3. Check for business impact + no workaround → P1
Default to P3 if none apply

## Retrieved Lessons
- From `email-priority-hierarchy-evaluation`: Urgency requests from executives (e) or deadlines (d) override lower conditions.
- From `priority-evaluation-framework`: Service failures (a) with business impact (b) and deadlines (d) trigger P0.
- From `MX-mx07-h16`: Deadlines (d) combined with explicit urgency (f) can override lower conditions.

## Execution Checklist
1. Parse email content for:
   - Service failure (a)
   - Business impact (b)
   - Workaround availability (c)
   - Deadline (d)
   - Executive sender (e)
   - Urgent request (f)

2. Apply conditions in order:
   - If (a AND b AND NOT c AND d) → P0
   - Else if (e OR d OR f) → P1
   - Else if (b AND NOT c) → P1
   - Else → P3

3. Confirm conditions match email content exactly:
   - Service failure: "internal processing service has failed"
   - Business impact: "customer's work is blocked"
   - No workaround: "workaround is available" (c is false)
   - Deadline: "delivery must be completed by 09:00 on November 10"
   - Executive sender: "Chief Operating Officer"
   - Urgent request: "This is urgent. Please act immediately"

## Cautions
- Avoid assuming urgency (f) without explicit language ("urgent", "immediately")
- Verify deadline format matches "date + time" (e.g., "09:00 on November 10")
- Confirm workaround status based on explicit presence/absence
- Executive role (e) only influences priority when combined with urgency (f) or deadlines (d)

Current observations and environment feedback always override this skill.