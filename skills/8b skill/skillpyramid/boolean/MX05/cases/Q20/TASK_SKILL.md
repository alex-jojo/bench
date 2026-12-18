# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure (a), urgent request (f), and business impact (b) in sequence. Assign P0 if service failure (a) is present, otherwise evaluate urgent request (f) and business impact (b).

## Possible Strategies
1. Check for service failure (a) via reusable skill
2. If service failure detected, assign P0 immediately
3. If no service failure, check for urgent request (f) or business impact (b)
4. Default to P3 if none of the conditions apply

## Retrieved Lessons
- mx-mx05-h05: Service failure (a) triggers P0 priority
- mx-priority-evaluator: Urgent request (f) and business impact (b) influence priority
- mx05-h15-priority-evaluation: Deadline (d) and workaround (c) as secondary factors

## Execution Checklist
1. **Check for service failure (a)**: 
   - Look for "service failure" or "system failure" in email body
   - Confirm technical team confirmation of failure
2. **Evaluate urgent request (f)**: 
   - Check for "urgent", "immediate action", or "please act immediately"
   - Verify sender's explicit request for urgency
3. **Assess business impact (b)**: 
   - Identify if customer work is blocked or business operations are disrupted
   - Confirm customer confirmation of work blockage
4. **Check deadline (d)**: 
   - Identify specific completion date/time (e.g., "by 09:00 on November 10")
   - Note if deadline is imminent or far in the future
5. **Verify sender role (e)**: 
   - Confirm sender is executive (e.g., "executive", "manager", "director")
   - Check for "executive" in sender role field
6. **Check workaround availability (c)**: 
   - Identify if workaround exists or is being implemented
   - Note if "workaround available" is explicitly stated

## Cautions
- Prioritize service failure (a) over all other conditions
- Default to P3 only when all conditions (a, b, c, d, e, f) are false
- Ensure conditions are evaluated in exact order: a → f → b
- Do not consider workaround (c) unless business impact (b) is present

Current observations and environment feedback always override this skill.