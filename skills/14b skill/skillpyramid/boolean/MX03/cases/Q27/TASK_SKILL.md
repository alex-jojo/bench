# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failures, business impact, deadlines, and sender urgency.

## Possible Strategies
1. Check for service failure (a) AND business impact (b) → assign P0
2. If not P0, check for no workaround (c) AND deadline (d) → assign P1
3. If not P0/P1, check for executive sender (e) OR urgent request (f) → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- **priority-evaluation-framework**: Confirmed that service failure + business impact (a+b) triggers P0, and conditions must be evaluated in strict order.
- **MX-mx03-h05**: No workaround (c) OR deadline (d) alone can trigger P1, but combined with other conditions may require re-evaluation.
- **MX-mx03-h12**: Executive sender (e) with urgent request (f) can override other factors to trigger P0, even without a deadline.

## Execution Checklist
1. **Check Condition 1 (P0)**:
   - Confirm if the email reports a service failure (a = true)
   - Confirm if the customer's business is affected (b = true)
   - If both true, assign **P0** immediately

2. **Check Condition 2 (P1)**:
   - If Condition 1 is false, check if no workaround is available (c = true)
   - Check if a deadline is stated (d = true)
   - If both true, assign **P1**

3. **Check Condition 3 (P2)**:
   - If Conditions 1-2 are false, check if the sender is an executive (e = true)
   - Check if the sender explicitly requests urgent action (f = true)
   - If either is true, assign **P2**

4. **Default (P3)**:
   - If none of the above conditions are met, assign **P3**

## Cautions
- Strictly follow condition evaluation order: P0 → P1 → P2 → P3
- A deadline (d) alone does not trigger P1 unless paired with no workaround (c)
- Executive sender (e) or urgent request (f) only triggers P2 if Conditions 1-2 are false
- "Follow usual schedule" requests explicitly negate urgent action (f = false)
- Do not assume executive status (e) alone justifies P0 without meeting Condition 1

Current observations and environment feedback always override this skill.