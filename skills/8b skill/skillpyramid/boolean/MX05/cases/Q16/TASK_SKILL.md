# Email Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failure, urgent requests, and deadlines according to organizational policy.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If no service failure, check if the sender explicitly requests urgent/immediate action (f). If true, assign **P0**.
3. If no urgent request, check for a stated deadline (d). If true, assign **P1**.
4. If none of the above, default to **P3**.

## Retrieved Lessons
- **mx-priority-evaluator**: Service failure (a) triggers **P0** priority.
- **mx-mx05-h16**: Urgent requests (f) override deadlines (d) for **P0** priority.
- **mx05-h15-priority-evaluation**: Prioritize service failure checks before other conditions.

## Execution Checklist
1. **Check service failure (a)**: Is the email reporting a service failure?  
   - If **yes**, assign **P0** and exit.  
   - If **no**, proceed to next step.  

2. **Check urgent request (f)**: Does the sender explicitly ask for urgent/immediate action?  
   - If **yes**, assign **P0** and exit.  
   - If **no**, proceed to next step.  

3. **Check deadline (d)**: Is there a stated deadline for completing the work?  
   - If **yes**, assign **P1** and exit.  
   - If **no**, proceed to next step.  

4. **Default to P3**: If none of the above conditions apply, assign **P3**.  

## Cautions
- Ensure conditions are evaluated in strict order: **a > f > d**.  
- Urgent requests (f) take precedence over deadlines (d) even if both are present.  
- Service failure (a) overrides all other conditions.  
- Default to **P3** only when all conditions (a, f, d) are explicitly false.  

Current observations and environment feedback always override this skill.