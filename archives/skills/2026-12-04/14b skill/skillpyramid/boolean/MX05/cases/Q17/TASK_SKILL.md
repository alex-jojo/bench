# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using hierarchical condition checks based on service status, business impact, deadlines, and sender role.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for P0 (service failure + business impact + no workaround)
2. Check for P1 (no workaround OR deadline exists)
3. Check for P2 (executive sender OR explicit urgency request)
4. Default to P3 if none apply

## Retrieved Lessons
- Hierarchical condition checks from `email-priority-evaluation-framework` ensure P0 takes precedence over all other conditions
- Deadline (d) alone triggers P1 as shown in `MX-mx05-h04` when no higher priority conditions apply
- Executive sender (e) only escalates to P2 when paired with explicit urgency request (f), per `MX-mx05-h10`

## Execution Checklist
1. **Check P0 Conditions**:
   - Confirm service failure (a) is false (service is running normally)
   - Confirm business impact (b) is false (customer work unaffected)
   - Confirm no workaround (c) is false (workaround available)
   - → All false, skip P0

2. **Check P1 Conditions**:
   - Confirm no workaround (c) is false
   - Confirm deadline (d) is true (delivery must be completed by 09:00 on November 10)
   - → Deadline exists, assign P1

3. **Check P2 Conditions**:
   - Confirm executive sender (e) is true (Chief Operating Officer)
   - Confirm urgency request (f) is false (instruction to "follow up on the usual schedule")
   - → f is false, skip P2

4. **Default to P3**:
   - No higher priority conditions met, but P1 already applied

## Cautions
- Strictly follow evaluation order: P0 → P1 → P2 → P3
- Deadline (d) alone triggers P1 even without business impact
- Executive sender (e) does not automatically trigger P2 without explicit urgency request (f)
- Workaround availability (¬c) prevents P0 even with service failure and business impact

Current observations and environment feedback always override this skill.