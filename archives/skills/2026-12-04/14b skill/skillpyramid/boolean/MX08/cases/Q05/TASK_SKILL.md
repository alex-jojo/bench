# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by sequentially evaluating conditions involving service failure, business impact, workaround availability, deadlines, executive senders, and explicit urgency requests.

## Possible Strategies
Evaluate three hierarchical conditions in sequence:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. Check if deadline (d) is stated with executive sender (e) → assign P1; or if deadline (d) or urgency (f) is present → assign P1/P2 based on context
3. Check if business impact (b) and no workaround (c) are true → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- From "email-priority-evaluation-framework": Conditions must be evaluated in strict order (a→b→c→d→e→f), with P0 taking precedence over all other conditions.
- From "MX-mx08-h20": If a, b, and c are all true, assign P0 immediately. Deadlines and sender roles are irrelevant in this case.
- From "MX-mx08-h18": If b (business impact) and c (no workaround) are true, assign P1 even without service failure (a) or deadline (d).

## Execution Checklist
1. **Check Condition 1 (P0):** 
   - Confirm service failure (a) is true
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If all three are true → assign **P0**

2. **Check Condition 2 (P1/P2):**
   - If deadline (d) is stated and sender is executive (e) → assign **P1**
   - If deadline (d) is stated or urgency (f) is requested (without higher-priority conditions) → assign **P1** if business impact (b) is true, else **P2**
   - If executive sender (e) with urgency (f) but no deadline (d) → assign **P2**

3. **Check Condition 3 (P2):**
   - If business impact (b) is true and no workaround (c) is available → assign **P2**

4. **Default (P3):**
   - If none of the above conditions apply → assign **P3**

## Cautions
- Conditions must be evaluated in strict sequence (a→b→c→d→e→f)
- P0 takes precedence over all other conditions
- P3 is only used when no higher conditions are met
- Executive sender (e) and urgency (f) influence P1/P2 but do not override P0
- "No workaround available" must be explicitly stated to trigger condition c
- Deadlines (d) must be explicitly stated in the email to count

Current observations and environment feedback always override this skill.