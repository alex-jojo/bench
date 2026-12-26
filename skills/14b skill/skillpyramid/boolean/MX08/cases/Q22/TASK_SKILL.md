# Email Priority Evaluation Hierarchical System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchical evaluation of service failure, customer impact, workaround availability, deadlines, executive senders, and explicit urgency requests.

## Possible Strategies
1. **P0 Priority Check**: Evaluate if service failure (a), customer business impact (b), and no workaround (c) are all true.
2. **P1 Priority Check**: If P0 conditions are false, check if (explicit urgency request (f) + deadline (d)) or (customer impact (b) + deadline (d)) are true.
3. **P2 Priority Check**: If P0 and P1 conditions are false, check if sender is executive (e) or deadline (d) is stated.
4. **Default to P3**: If none of the above conditions are met.

## Retrieved Lessons
- **hierarchical-email-priority-evaluation-pattern**: Confirms that conditions must be evaluated in strict order (P0 > P1 > P2 > P3) with higher-priority conditions overriding lower ones.
- **MX-mx08-h06**: Highlights that urgent deadlines combined with customer impact (b + d) justify P1 even without explicit urgency (f).
- **MX-mx08-h18**: Emphasizes that blocked customer work (b) and no workaround (c) trigger P0, but only when service failure (a) is also present.

## Execution Checklist
1. **Check for P0**: 
   - Confirm if service failure (a) is reported.
   - Verify if customer business is affected (b).
   - Check if no workaround is available (c).
   - If all three are true, assign **P0**.

2. **Check for P1** (if P0 is false):
   - Determine if explicit urgency request (f) and deadline (d) are both present.
   - OR check if customer impact (b) and deadline (d) are both present.
   - If either combination is true, assign **P1**.

3. **Check for P2** (if P0 and P1 are false):
   - Confirm if sender is an executive (e).
   - OR check if a deadline (d) is stated.
   - If either is true, assign **P2**.

4. **Default to P3**:
   - If none of the above conditions are met, assign **P3**.

## Cautions
- **Service failure (a)** takes precedence over all other conditions if true.
- **Explicit urgency request (f)** must be explicitly stated to trigger P1 or P2.
- **Deadlines (d)** must be explicitly stated, even if near or far.
- **Executive sender (e)** alone does not justify higher priority unless paired with other conditions.
- **Workaround availability (c)** is only relevant for P0 when combined with a and b.

Current observations and environment feedback always override this skill.