# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by sequentially evaluating conditions involving service failures, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign **P0** immediately.
2. If deadline (d) is stated or sender is executive (e) → assign **P1**.
3. If explicit urgency request (f) is present → assign **P2**.
4. Default to **P3** if none of the above conditions apply.

## Retrieved Lessons
- **email-priority-evaluation-framework**: Hierarchical condition evaluation prioritizes service failure + business impact + no workaround as P0.
- **MX-mx08-h20**: Confirms that a combination of service failure, customer impact, and no workaround triggers P0 regardless of deadlines or sender role.
- **MX-mx08-h18**: Notes that business impact + no workaround can trigger P1 if service failure is absent, but this is secondary to the P0 condition.

## Execution Checklist
1. **Check Condition 1 (P0):** Confirm all three facts: 
   - Service failure (a) is true ("internal processing service has failed")
   - Business impact (b) is true ("customer work is blocked")
   - No workaround (c) is true ("no workaround available")
   → Assign **P0** if all true.
   
2. **Check Condition 2 (P1):** If Condition 1 fails, check:
   - Deadline (d) is stated (email says "no delivery date or completion deadline agreed" → **d is false**)
   - Sender is executive (e) is true (COO)
   → Since d is false but e is true, this would normally trigger P1, but Condition 1 takes precedence.

3. **Check Condition 3 (P2):** If Conditions 1-2 fail, check:
   - Explicit urgency request (f) is false ("follow usual schedule" explicitly negates urgency)
   → No P2 assignment.

4. **Default to P3:** If none of the above apply, assign **P3**.

## Cautions
- **Condition 1 (P0) overrides all other factors**, including deadlines and sender role.
- "Follow usual schedule" explicitly sets **f = false**, even if a deadline is near.
- No deadline mentioned means **d = false** despite service impact.
- Executive sender (e) only affects priority if Condition 1 fails.

Current observations and environment feedback always override this skill.