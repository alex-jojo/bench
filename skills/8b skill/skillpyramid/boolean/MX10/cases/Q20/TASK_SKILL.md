# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails based on service failure, customer impact, deadlines, and sender urgency using organizational policy conditions.

## Possible Strategies
1. Check if service failure (a) and customer impact (b) are confirmed
2. Verify if no workaround (c) or deadline (d) exists
3. Confirm if sender is executive (e) or urgent action (f) is requested
4. Default to P3 if all conditions are false

## Retrieved Lessons
- When service failure (a) and customer impact (b) are confirmed, assign P0 (mx-mx10-h11)
- Use sequential condition checking framework for priority determination (condition-evaluation-for-priority-assignment)
- P1 is assigned when customer blocked (b) or no workaround (c) exists (mx-mx10-h03)
- P3 is default when all conditions (a, b, c) are false (mx-mx10-h01)

## Execution Checklist
1. **Check service failure (a) and customer impact (b):**  
   - Email states "internal processing service has failed" (a = true)  
   - Customer confirms work is blocked (b = true)  
   → Both conditions confirmed → Assign **P0**

2. **Verify other conditions (c, d, e, f):**  
   - Workaround available (c = false)  
   - Deadline stated (d = true)  
   - Sender is Project Specialist (e = false)  
   - Explicit urgent request (f = true)  
   → These conditions are irrelevant since P0 was already triggered by (a AND b)

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Deadline (d) and urgent request (f) only override if earlier conditions are false
- Executive status (e) and urgent request (f) do not override service failure (a)
- Always verify explicit confirmation of conditions in the email text

Current observations and environment feedback always override this skill.