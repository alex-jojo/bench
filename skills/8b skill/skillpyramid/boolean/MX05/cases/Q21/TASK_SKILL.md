# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure, executive sender, urgent requests, and business impact according to organizational policies.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If no service failure, check if the sender is an executive (e). If true, assign **P0**.
3. If no executive sender, check for explicit urgent request (f). If true, assign **P1**.
4. If no urgent request, check if the customer's business is affected (b). If true, assign **P1**.
5. If no business impact, check for a deadline (d). If true, assign **P1**.
6. If no deadline, check if no workaround is available (c). If true, assign **P1**.
7. If none of the above conditions apply, default to **P3**.

## Retrieved Lessons
- **mx-priority-evaluator**: Service failure (a) triggers P0, and executive sender (e) overrides other conditions.
- **mx-mx05-h05**: Executive senders (e) and urgent requests (f) are prioritized over business impact (b).
- **mx-mx05-h10**: Urgent requests (f) and deadlines (d) are secondary conditions after service failure (a).
- **mx05-h13-priority-evaluation**: Executive sender (e) and urgent request (f) directly influence priority, with e taking precedence.

## Execution Checklist
- **Check service failure (a)**: Is the email reporting a service failure?  
  - If **yes**, assign **P0** and exit.  
  - If **no**, proceed to next step.  
- **Check executive sender (e)**: Is the sender an executive?  
  - If **yes**, assign **P0** and exit.  
  - If **no**, proceed to next step.  
- **Check urgent request (f)**: Does the email explicitly ask for urgent or immediate action?  
  - If **yes**, assign **P1** and exit.  
  - If **no**, proceed to next step.  
- **Check business impact (b)**: Is the customer's business affected?  
  - If **yes**, assign **P1** and exit.  
  - If **no**, proceed to next step.  
- **Check deadline (d)**: Is there a stated deadline for completing the work?  
  - If **yes**, assign **P1** and exit.  
  - If **no**, proceed to next step.  
- **Check workaround availability (c)**: Is there no workaround available?  
  - If **yes**, assign **P1** and exit.  
  - If **no**, proceed to next step.  
- **Default to P3**: If none of the conditions apply, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order: **a > e > f > b > d > c**.  
- Executive sender (e) overrides business impact (b) but not service failure (a).  
- Default to **P3** only when all conditions (a, e, f, b, d, c) are false.  
- Ensure no deadline (d) or urgent request (f) is overlooked, even if implied.  
- Verify that no workaround (c) is present when business impact (b) is significant.  

Current observations and environment feedback always override this skill.