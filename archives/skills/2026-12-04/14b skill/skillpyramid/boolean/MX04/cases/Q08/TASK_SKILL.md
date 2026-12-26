# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for P0 (service failure + business impact + no workaround)
2. Check for P1 (business impact OR no workaround OR deadline)
3. Check for P2 (executive sender OR urgent request)
4. Default to P3 if none apply

## Retrieved Lessons
- From *hierarchical-email-priority-evaluation*: Conditions must be evaluated in exact sequence with higher priorities overriding lower ones.
- From *MX-mx04-h09*: When service failure blocks the customer but a workaround exists, prioritize as P1.
- From *MX-mx04-h03*: Business impact (b) with available workaround (¬c) still triggers P1 due to the presence of b.

## Execution Checklist
1. **Check for P0**:
   - Confirm service failure (a) is true
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If all true → assign **P0**

2. **Check for P1**:
   - Confirm business impact (b) is true OR
   - Confirm no workaround (c) is true OR
   - Confirm deadline (d) is true
   - If any true → assign **P1**

3. **Check for P2**:
   - Confirm executive sender (e) is true OR
   - Confirm urgent request (f) is true
   - If any true → assign **P2**

4. **Default to P3**:
   - If none of the above conditions are met → assign **P3**

## Cautions
- Requires precise fact extraction from email content (e.g., distinguishing "workaround available" vs "no workaround")
- Sender role classification (executive vs non-executive) may require external validation
- Default P3 may not account for implicit urgency not explicitly stated in the email

Current observations and environment feedback always override this skill.