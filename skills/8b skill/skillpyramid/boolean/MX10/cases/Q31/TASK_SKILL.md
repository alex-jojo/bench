# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails based on service failure, customer impact, deadlines, and other organizational policy conditions.

## Possible Strategies
Evaluate six conditions in sequence: service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f). Assign priority based on the first true condition or default to P3.

## Retrieved Lessons
- **Condition-evaluation-for-priority-assignment**: Use strict order (a → b → c → d → e → f) to determine priority. 
- **MX-mx10-h03**: Prioritize P2 if customer business is blocked (b) or no workaround (c) exists, but only if earlier conditions (a) are false.
- **MX-mx10-h11**: Assign P0 if both service failure (a) and customer impact (b) are confirmed.
- **MX-mx10-h13**: Assign P1 for service failure (a) with customer impact (b) and available workaround (c false).

## Execution Checklist
1. **Check service failure (a)**: "internal processing service is running normally" → **false**.
2. **Check customer impact (b)**: "customer's work is blocked" → **true**. 
   - Assign **P1** (per condition-evaluation-for-priority-assignment) since b is true.
3. **Verify deadline (d)**: "delivery must be completed by 09:00 on November 10" → **true**, but this is irrelevant after b is true.
4. **Check executive sender (e)**: "Project Specialist" → **false**.
5. **Check urgent request (f)**: "follow up on the usual schedule" → **false** (no explicit urgent request).

## Cautions
- Prioritize **P1** when customer impact (b) is confirmed, even with deadlines (d).
- Ensure no conflicting conditions override earlier true conditions (e.g., b > d).
- Default to **P3** only if all conditions (a, b, c, d, e, f) are false.

Current observations and environment feedback always override this skill.