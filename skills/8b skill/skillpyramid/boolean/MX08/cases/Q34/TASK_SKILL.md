# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender role using ordered conditions.

## Possible Strategies
1. Check if service failure (a) and customer impact (b) are both true, or if no workaround (c) is available → Assign **P0**
2. If no higher-priority conditions, check for explicit deadline (d) → Assign **P1**
3. If no higher-priority conditions, check for executive sender (e) or urgent request (f) → Assign **P2**
4. Default to **P3** if none of the above conditions apply

## Retrieved Lessons
- **Condition 1** takes precedence: If service failure (a) and customer impact (b) are both true, or no workaround (c) is available, prioritize **P0** regardless of other factors.
- **Condition 2** (deadline) only applies if conditions 1 is false. A deadline alone does not override service failure or customer impact.
- **Condition 3** (executive sender/urgent request) only applies if conditions 1 and 2 are false. Executive status alone does not elevate priority without meeting condition 1 or 2.
- **Default P3** is used only when all conditions (a, b, c, d, e, f) are false.

## Execution Checklist
1. **Check service failure (a)**: Is the email reporting a service failure?  
   - Yes → **P0** (skip remaining checks)  
   - No → Proceed to next check  

2. **Check customer impact (b) and workaround (c)**:  
   - If customer impact (b) is true and no workaround (c) is available → **P0**  
   - If no workaround (c) is available but customer impact (b) is false → **P0**  
   - If neither condition is met → Proceed to next check  

3. **Check deadline (d)**:  
   - If deadline (d) is explicitly stated → **P1**  
   - If no deadline → Proceed to next check  

4. **Check sender (e) or urgent request (f)**:  
   - If sender is executive (e) or urgent request (f) is explicitly stated → **P2**  
   - If neither condition is met → **P3**  

## Cautions
- Always evaluate conditions in order: **Condition 1 > Condition 2 > Condition 3**.  
- **P0** takes precedence over all other conditions.  
- **P1** only applies if conditions 1 is false.  
- **P2** only applies if conditions 1 and 2 are false.  
- **P3** is the default only when all conditions (a, b, c, d, e, f) are false.  

Current observations and environment feedback always override this skill.