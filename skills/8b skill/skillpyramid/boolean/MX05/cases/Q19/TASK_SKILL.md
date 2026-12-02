# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails using a hierarchical condition evaluation schema that prioritizes service failure/business impact over deadlines/executives, and urgent requests over all other conditions.

## Possible Strategies
Evaluate three ordered conditions: 
1. Check for service failure (a), business impact (b), or no workaround (c). 
2. Check for deadline (d) or executive sender (e). 
3. Check for explicit urgent request (f). 
The first true condition dictates the priority. If all are false, default to P3.

## Retrieved Lessons
- **Executive sender (e)** with no higher-priority conditions (a/b/c) triggers **P1**. 
- **Urgent request (f)** overrides all conditions if present. 
- **Deadline (d)** alone does not trigger P0 unless combined with a or b. 
- **Service failure (a)** or **business impact (b)** take precedence over deadlines (d) or executives (e). 

## Execution Checklist
1. **Check for service failure (a), business impact (b), or no workaround (c):**  
   - If any are true → **P0**.  
   - If false, proceed to next condition.  
2. **Check for deadline (d) or executive sender (e):**  
   - If true → **P1**.  
   - If false, proceed to next condition.  
3. **Check for explicit urgent request (f):**  
   - If true → **P2**.  
   - If false, default to **P3**.  

## Cautions
- **Condition order is strict**: (a/b/c) > (d/e) > f.  
- **Executive sender (e)** and **urgent request (f)** are separate conditions.  
- **Deadline (d)** takes precedence over business impact (b) and workaround (c).  
- **Feedback overrides all**: Current observations and environment feedback always override this skill.