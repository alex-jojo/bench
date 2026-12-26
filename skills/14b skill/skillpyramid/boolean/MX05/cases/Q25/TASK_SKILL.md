# Email Priority Evaluation by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) using a strict sequence of condition checks that override each other in fixed order.

## Possible Strategies
Evaluate conditions in this strict sequence:
1. Check if a (service failure) AND b (business impact) AND c (no workaround) → assign P0
2. If not, check if (d (deadline) AND e (executive sender)) OR (d AND f (urgent request)) → assign P1
3. If not, check if f (urgent request) → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- **Priority-Evaluation-By-Condition-Order**: Conditions must be evaluated in strict order (P0 → P1 → P2 → P3). Earlier conditions override later ones.
- **Hierarchical-Email-Priority-Evaluation**: Service failure + business impact + no workaround (a+b+c) is the highest priority (P0) when all three are true.
- **MX-mx05-h04**: When a service failure (a) is confirmed, business impact (b) is present, and no workaround (c) exists, P0 is appropriate even if the sender is not an executive (e) or there is a deadline (d).

## Execution Checklist
1. **Identify condition a+b+c**:
   - Check if the email reports a service failure (a)
   - Check if the customer's business is affected (b)
   - Check if no workaround is available (c)
   - If all true → assign **P0**

2. **Evaluate deadline with sender status**:
   - If a+b+c not all true, check if:
     - (d (deadline) AND e (executive sender)) OR
     - (d AND f (urgent request))
   - If true → assign **P1**

3. **Check for explicit urgency request**:
   - If none of the above, check if f (urgent request) is explicitly stated
   - If true → assign **P2**

4. **Default to P3** if none of the above conditions apply

## Cautions
- Strictly follow condition evaluation order; earlier conditions override later ones.
- Sender role determination requires explicit executive title (e.g., "COO", "CEO").
- Deadline interpretation must include any stated timeframe regardless of proximity.
- If a, b, c are all true, assign P0 even if other conditions (d, e, f) are present.

Current observations and environment feedback always override this skill.