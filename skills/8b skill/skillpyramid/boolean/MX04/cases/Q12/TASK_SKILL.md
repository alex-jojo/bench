# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) based on service failures, business impact, deadlines, and urgency factors.

## Possible Strategies
1. Check if deadline (d) and no workaround (c) are both true
2. Verify service failure (a) and business impact (b) or no workaround (c)
3. Confirm executive sender (e) or urgent request (f)
4. Default to P3 if none apply

## Retrieved Lessons
- When (d AND c) is true, assign **P0** (deadline + no workaround)
- When (a AND b) OR c is true, assign **P1** (service failure + business impact or no workaround)
- When (e OR f) is true, assign **P2** (executive sender or urgent request)
- Default to **P3** if all conditions are false

## Execution Checklist
1. **Check for deadline (d) and no workaround (c)**: 
   - The email states delivery must be completed by 09:00 on November 10 (d = true) 
   - It confirms no workaround is available (c = true) 
   - **Condition 1 is true → Assign P0**

2. **Verify service failure (a) and business impact (b) or no workaround (c)**: 
   - Service failure (a = true) 
   - Customer's business is unaffected (b = false) 
   - No workaround (c = true) 
   - This condition would trigger P1 if Condition 1 was false

3. **Confirm executive sender (e) or urgent request (f)**: 
   - Sender is an executive (e = true) 
   - Explicit urgent request (f = true) 
   - This condition would trigger P2 if Conditions 1 and 2 were false

4. **Default to P3**: 
   - Only applicable if all conditions (a, b, c, d, e, f) are false

## Cautions
- Always prioritize **Condition 1 (d AND c)** over other conditions
- Executive status (e) and urgent requests (f) only override if earlier conditions are false
- The presence of a deadline (d) and no workaround (c) directly activates P0 regardless of other factors

Current observations and environment feedback always override this skill.