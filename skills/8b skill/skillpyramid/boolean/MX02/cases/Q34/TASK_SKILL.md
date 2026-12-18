# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by leveraging shared condition-checking logic to assign P0-P3 based on service failure, business impact, deadlines, and urgency.

## Possible Strategies
1. Extract key facts from the email content
2. Evaluate conditions in order: 
   - (a AND b) OR (d AND e) → P0
   - (c OR f) → P1
   - (e OR f) → P2
   - Default to P3 if all conditions are false
3. Apply the first true condition's priority

## Retrieved Lessons
- Uses standardized condition evaluation from `condition-priority-evaluation` to ensure consistent priority determination
- Prioritizes service failures with business impact (P0) over other factors
- Handles executive senders (e) and urgent requests (f) as secondary conditions

## Execution Checklist
- Confirm service failure (a) is explicitly stated in the email
- Verify business impact (b) is confirmed by the customer
- Check for no workaround (c) availability
- Identify if deadline (d) is explicitly stated
- Determine if sender is executive (e)
- Check for explicit urgent request (f)
- Apply first true condition's priority (P0-P3)

## Cautions
- Assumes standard condition order; overrides with explicit deadlines or executive requests
- Requires complete email content for accurate fact extraction
- Does not consider implicit urgency beyond explicit requests or deadlines
- Prioritizes P0 for service failures with business impact over other factors

Current observations and environment feedback always override this skill.