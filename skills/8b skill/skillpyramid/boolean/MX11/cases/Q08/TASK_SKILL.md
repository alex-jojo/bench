# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on service failure, customer impact, deadlines, executive urgency, and workaround availability.

## Possible Strategies
1. **Check for service failure (a)** and **customer impact (b)** first. If both are true, assign **P0**.
2. If no service failure but **customer impact (b)** is true, evaluate **deadline (d)** or **executive urgency (e/f)** next.
3. If **deadline (d)** exists, assign **P1** regardless of other factors.
4. If **executive sender (e)** or **urgent request (f)** is detected, assign **P2**.
5. If **no workaround (c)** is available, prioritize as **P0**.
6. Default to **P3** if none of the above conditions apply.

## Retrieved Lessons
- **mx-priority-check**: Prioritize P0 for service failure (a) and customer impact (b).
- **priority-assessment**: Use P0 for no workaround (c), P1 for deadlines (d), and P2 for executive urgency (e/f).
- **mx-email-priority-check**: Evaluate conditions in order: a → b → d/e/f, with P3 as default.

## Execution Checklist
1. **Identify service failure (a)**: Check if the email reports a service failure.  
   - *If true*: Assign **P0** and skip remaining checks.  
   - *If false*: Proceed to next condition.  

2. **Check customer impact (b)**: Verify if the customer's business is affected.  
   - *If true*: Proceed to evaluate **deadline (d)** or **executive urgency (e/f)**.  
   - *If false*: Proceed to next condition.  

3. **Evaluate deadline (d)**: Check if a deadline is explicitly stated.  
   - *If true*: Assign **P1** and skip remaining checks.  
   - *If false*: Proceed to next condition.  

4. **Check executive urgency (e/f)**: Identify if the sender is an executive or explicitly requests urgent action.  
   - *If true*: Assign **P2** and skip remaining checks.  
   - *If false*: Proceed to next condition.  

5. **Check workaround availability (c)**: Confirm if no workaround is available.  
   - *If true*: Assign **P0** and skip remaining checks.  
   - *If false*: Proceed to default.  

6. **Default to P3**: If none of the above conditions are met, assign **P3**.  

## Cautions
- **Condition order is critical**: Always evaluate a → b → d/e/f → c before defaulting.  
- **Avoid overriding**: Service failure (a) or customer impact (b) always take precedence over deadlines (d) or urgency (e/f).  
- **Deadline urgency**: If a deadline is imminent, prioritize P0 even if d is true.  
- **Workaround impact**: No workaround (c) triggers P0 regardless of other factors.  

Current observations and environment feedback always override this skill.