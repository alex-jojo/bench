# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using organizational policy rules that evaluate service failure, business impact, deadlines, and sender urgency in a strict hierarchical order.

## Possible Strategies
1. Check for P0: Service failure (a) + business impact (b) + no workaround (c)
2. Check for P1: Business impact (b) OR no workaround (c) OR deadline (d)
3. Check for P2: Executive sender (e) OR urgent request (f)
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Confirms strict hierarchical evaluation of conditions (a-f) with higher priority conditions overriding lower ones.
- **email-priority-determination**: Validates the exact sequence of condition evaluation (P0 > P1 > P2 > P3).
- **MX-mx04-h09**: Demonstrates that when service failure (a) and business impact (b) are present but workaround exists (¬c), priority is P1.
- **MX-mx04-h17**: Confirms that service failure (a) with deadline (d) but no business impact (¬b) results in default P3.
- **MX-mx04-h05**: Shows that executive sender (e) alone does not override lack of business impact (¬b) and urgency (¬f).

## Execution Checklist
1. **Identify conditions**: Parse email for presence of:
   - Service failure (a)
   - Business impact (b)
   - No workaround (c)
   - Deadline (d)
   - Executive sender (e)
   - Urgent request (f)
2. **Evaluate in order**:
   - If (a AND b AND c) → P0
   - Else if (b OR c OR d) → P1
   - Else if (e OR f) → P2
   - Else → P3 (default)
3. **Verify sender role**: Confirm whether sender is an executive (e) based on role field.
4. **Check for urgency**: Determine if sender explicitly requests urgent action (f) or asks to follow usual schedule.

## Cautions
- Strictly follow condition evaluation order (P0 > P1 > P2 > P3). Higher conditions override lower ones.
- Default to P3 **only** when all conditions (a-f) are false.
- Sender role classification (executive vs specialist) is critical for condition e.
- A deadline (d) alone does not guarantee P1 or P2 without business impact (b) or urgency (f).
- Workaround availability (c) is explicitly stated as "verified" or "available" in the email.

Current observations and environment feedback always override this skill.