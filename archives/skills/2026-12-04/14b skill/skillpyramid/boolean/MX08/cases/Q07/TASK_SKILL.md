# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using hierarchical evaluation of service failure, business impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate three ordered conditions sequentially:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If no deadline (d) or urgent request (f) exists, and conditions from step 1 are false → check if business impact (b) and no workaround (c) are true → assign P1
3. If none of the above conditions apply → default to P3

## Retrieved Lessons
- From MX-mx08-h20: When a, b, and c are all true, assign P0 immediately regardless of deadlines or sender role
- From MX-mx08-h05: If a and b are false, even with a deadline or urgent request, default to P3
- From MX-mx08-h18: If b (business impact) and c (no workaround) are true, assign P1 even without service failure or deadline

## Execution Checklist
1. Check if service failure (a), business impact (b), and no workaround (c) are all true
   - If true → assign P0
2. If not, check if business impact (b) and no workaround (c) are both true
   - If true → assign P1
3. If not, check if any of the following are true:
   - Deadline (d) is stated and sender is executive (e)
   - Deadline (d) is stated or urgent request (f) is requested
   - Executive sender (e) with urgent request (f) but no deadline
   - If any of these → assign P1 or P2 based on presence of business impact or workaround status
4. If none of the above conditions apply → assign P3

## Cautions
- Conditions must be evaluated in strict order (a→b→c→d→e→f)
- P0 takes precedence over all other conditions
- P3 is only used when no higher conditions are met
- Executive sender (e) and urgency (f) influence P1/P2 but do not override P0
- Ensure all six facts (a-f) are uniquely allocated across conditions

Current observations and environment feedback always override this skill.