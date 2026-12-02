# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency into P0-P3 based on service failure, business impact, deadlines, and sender authority.

## Possible Strategies
1. Check for service failure (a) first - this triggers P0
2. If no service failure, evaluate customer impact (b) and deadline (d) for P1
3. If neither, check for no workaround (c), executive sender (e), or urgent request (f) for P2
4. Default to P3 if none of the above apply

## Retrieved Lessons
- Service failures (a) always trigger P0 regardless of other factors
- Deadlines (d) and executive senders (e) are secondary conditions
- Urgent requests (f) and no workaround (c) elevate priority to P2 when service is normal
- The priority hierarchy strictly follows the order of conditions

## Execution Checklist
1. **Check for service failure (a):** 
   - Does the email state "service has failed" or similar?
   - If yes → Assign **P0**

2. **Check for customer impact (b) and deadline (d):** 
   - Is the customer's work blocked and is there a specific delivery deadline?
   - If yes → Assign **P1**

3. **Check for no workaround (c), executive sender (e), or urgent request (f):** 
   - Is there no workaround available? Is the sender an executive? Is urgent action requested?
   - If any are true → Assign **P2**

4. **Default to P3:** 
   - If none of the above conditions are met → Assign **P3**

## Cautions
- Always evaluate conditions in strict order (a → b/d → c/e/f)
- Service failures (a) override all other conditions
- Deadlines (d) and urgent requests (f) are secondary to service failures
- Executive senders (e) do not override service failures

Current observations and environment feedback always override this skill.