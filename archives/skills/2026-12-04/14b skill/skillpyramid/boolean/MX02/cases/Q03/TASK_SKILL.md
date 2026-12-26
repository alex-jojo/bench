# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical evaluation of service failure, business impact, workaround availability, deadlines, executive sender status, and explicit urgency requests.

## Possible Strategies
1. Check for service failure (a) combined with business impact (b) and no workaround (c) → P0
2. Check for deadline (d) combined with executive sender (e) → P0
3. Check for deadline (d) combined with urgent request (f) → P0
4. Check for executive sender (e) combined with urgent request (f) → P0
5. Check for service failure (a) combined with deadline (d) → P0
6. Check for service failure (a) combined with business impact (b) → P1
7. Check for urgent request (f) or no workaround (c) → P2
8. Check for deadline (d) or executive sender (e) → P1
9. Check for service failure (a) → P1
10. Check for business impact (b) → P1
11. Default to P3 if all conditions fail

## Retrieved Lessons
- From `email-priority-condition-evaluation`: Conditions must be evaluated in strict sequence with P3 as the fallback when no conditions apply.
- From `MX-mx02-h10`: Deadline (d) and executive sender (e) together trigger P0 even without service failure or workaround issues.
- From `MX-mx02-h13`: Executive urgency (e AND f) overrides lower-priority conditions when service failure (a) and business impact (b) are also true.

## Execution Checklist
1. Parse email content for presence of:
   - Service failure (a)
   - Business impact (b)
   - No workaround (c)
   - Deadline (d)
   - Executive sender (e)
   - Urgent request (f)

2. Evaluate conditions in strict sequence:
   - If a AND b AND c → P0
   - Else if d AND e → P0
   - Else if d AND f → P0
   - Else if e AND f → P0
   - Else if a AND d → P0
   - Else if a AND b → P1
   - Else if f OR c → P2
   - Else if d OR e → P1
   - Else if a → P1
   - Else if b → P1
   - Else → P3

3. Confirm the first true condition in the evaluation sequence determines the priority level.

## Cautions
- Do not assume executive status (e) alone justifies urgency without additional conditions.
- "Business impact" (b) must be explicitly confirmed by the customer.
- "Workaround availability" (c) is determined by whether the email explicitly states a workaround exists.
- Deadline (d) must be explicitly stated in the email, even if far in the future.
- Urgent request (f) requires explicit language like "urgent," "immediate action," or similar.

Current observations and environment feedback always override this skill.