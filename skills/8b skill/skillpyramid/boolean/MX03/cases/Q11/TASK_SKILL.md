# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failure, customer impact, deadlines, and sender authority according to organizational policy.

## Possible Strategies
1. Evaluate conditions in strict priority order: 
   - First check if (service failure AND customer impact) OR no workaround (condition 1)
   - Then check for stated deadline (condition 2)
   - Then check if sender is executive AND explicitly requested urgent action (condition 3)
2. If all conditions are false, default to P3
3. Prioritize conditions as defined in the condition-priority-mapping-schema

## Retrieved Lessons
- **Condition 1** is triggered by (a AND b) or c. In this case, service failure (a) is true but customer impact (b) is false, and workaround (c) is false. Thus, condition 1 is false.
- **Condition 2** requires a deadline (d), which is absent. 
- **Condition 3** needs both executive sender (e) and urgent request (f). While urgent request (f) is present, sender is not executive (e), making condition 3 false.
- The default priority (P3) applies when all conditions are false, which is the case here.

## Execution Checklist
- **Check condition 1**: Is (service failure AND customer impact) OR no workaround?  
  - Service failure (a) is true, customer impact (b) is false, no workaround (c) is false → **False**
- **Check condition 2**: Is there a stated deadline (d)?  
  - Deadline (d) is false → **False**
- **Check condition 3**: Is sender executive (e) AND urgent request (f)?  
  - Sender is Project Specialist (e false), urgent request (f true) → **False**
- **Default**: No conditions met → **Assign P3**

## Cautions
- Strictly follow condition evaluation order; earlier conditions override later ones
- Deadline (d) only elevates priority if prior conditions are false
- Executive sender (e) requires explicit urgent request (f) for condition 3
- Always verify the first true condition in the ordered evaluation

Current observations and environment feedback always override this skill.