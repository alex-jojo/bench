# Email Priority Evaluation Hierarchical

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured hierarchy of conditions: service failure, business impact, workaround availability, deadlines, executive senders, and explicit urgency requests.

## Possible Strategies
Apply three-tiered condition checks in strict order:
1. P0: Service failure + business impact + no workaround
2. P1: (Urgent request + deadline) OR (business impact + deadline)
3. P2: Executive sender OR deadline (if no higher conditions apply)
4. Default to P3 if none match

## Retrieved Lessons
- **hierarchical-email-priority-evaluation-pattern**: Confirms strict evaluation order (P0 > P1 > P2 > P3) and that individual factors like deadlines or executive status alone do not trigger higher priorities unless paired with other conditions.
- **MX-mx08-h06**: Highlights that urgent requests (f) and deadlines (d) together can justify P0/P1, but only if paired with business impact (b) or service failure (a).
- **email-priority-evaluation-framework**: Establishes that service failure (a) + no workaround (c) without business impact (b) does not automatically trigger P0 unless explicitly stated in policy.

## Execution Checklist
1. **Check for P0**:
   - Confirm if all three conditions are true: 
     - a = Service failure reported (true)
     - b = Customer business affected (false)
     - c = No workaround available (true)
   - If all true → Assign P0 (not applicable here)

2. **Check for P1**:
   - Confirm if either combination is true:
     - (f = Urgent request + d = Deadline) OR (b = Business impact + d = Deadline)
   - Current status: 
     - f = false (request to follow usual schedule)
     - d = false (no deadline)
     - b = false (business unaffected)
   - If true → Assign P1 (not applicable here)

3. **Check for P2**:
   - Confirm if either condition is true:
     - e = Sender is executive (false)
     - d = Deadline stated (false)
   - If true → Assign P2 (not applicable here)

4. **Default to P3**:
   - If none of the above conditions are met → Assign P3 (applies here)

## Cautions
- Avoid assuming urgency from absence of explicit signals (e.g., no deadline or urgent request).
- Do not conflate sender role with executive status unless explicitly stated.
- Maintain strict evaluation order to prevent priority escalation errors.
- MX-mx08-h02 shows that a + c without b may still be P0 under some policies, but this email explicitly states business is unaffected, so P0 is not triggered.

Current observations and environment feedback always override this skill.