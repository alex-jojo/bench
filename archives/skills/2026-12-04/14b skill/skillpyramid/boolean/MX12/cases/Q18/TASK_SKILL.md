# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email content against sequential conditions (service failure + business impact, deadline + no workaround, executive/urgent request) to determine priority, defaulting to P3 if none apply.

## Possible Strategies
1. Check for service failure, business impact, and no workaround (P0)
2. Verify deadline and executive sender (P1)
3. Confirm executive sender and urgent request (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- From mx-email-priority-framework: Conditions must be evaluated in strict sequence (P0 > P1 > P2 > P3). A workaround (¬c) reduces urgency even with business impact (b) or urgency requests (f).
- From MX-mx12-h06: When a, b, and c are all true, assign P0 immediately. If a deadline (d) is stated but no higher condition applies, it does not override lower conditions.
- From MX-mx12-h05: Urgency requests (f) must be explicitly made and paired with executive status (e) to elevate priority. A deadline (d) alone does not trigger urgency without explicit urgency request.

## Execution Checklist
1. **Check for P0 condition**:
   - Confirm service failure (a)
   - Confirm business impact (b)
   - Confirm no workaround (c)
   - If all true, assign P0

2. **Check for P1 condition**:
   - Confirm deadline (d)
   - Confirm executive sender (e)
   - If both true, assign P1

3. **Check for P2 condition**:
   - Confirm executive sender (e)
   - Confirm urgent request (f)
   - If both true, assign P2

4. **Default to P3**:
   - If none of the above conditions are met, assign P3

## Cautions
- Deadline proximity is not weighted in condition evaluation; only presence of a deadline matters.
- Executive sender status must be explicitly confirmed (e.g., "executive" in sender role).
- Workaround availability (¬c) directly reduces priority, even with service failure and business impact.
- Urgency requests (f) only elevate priority when paired with executive sender (e).

Current observations and environment feedback always override this skill.