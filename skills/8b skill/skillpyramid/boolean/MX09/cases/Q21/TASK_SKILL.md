# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating six conditions in sequence, prioritizing service failure, customer impact, or no workaround for P0, followed by deadlines/executives for P1, and urgent requests for P2, defaulting to P3.

## Possible Strategies
1. **Check for P0 Conditions**: Evaluate if the email reports a service failure (a), customer business impact (b), or no workaround (c). 
2. **Check for P1 Conditions**: If no P0 conditions are met, evaluate for deadlines (d) or executive sender (e).
3. **Check for P2 Conditions**: If no P0/P1 conditions are met, evaluate for explicit urgent requests (f).
4. **Default to P3**: If no conditions are met, assign P3.

## Retrieved Lessons
- **Priority-Assignment-Conditions**: Use structured evaluation of a-f conditions in order.
- **MX-mx09-h16**: Assign P3 when customer business is blocked (b) but workaround exists (c) with no deadline/urgent request.
- **MX-mx09-h03**: Assign P2 to executives (e) or urgent requests (f) when no higher-priority conditions apply.
- **Priority-P0-Triggers**: P0 is assigned when a, b, or c is true, overriding d/e/f.

## Execution Checklist
- **Check Condition 1**: Is the email reporting a service failure (a), customer business impact (b), or no workaround (c)?  
  - If **yes**, assign **P0**.  
  - If **no**, proceed to Condition 2.  
- **Check Condition 2**: Is there a deadline (d) or executive sender (e)?  
  - If **yes**, assign **P1**.  
  - If **no**, proceed to Condition 3.  
- **Check Condition 3**: Is there an explicit urgent request (f)?  
  - If **yes**, assign **P2**.  
  - If **no**, assign **P3** as default.  

## Cautions
- **Absolute Priority**: Service failure (a), customer impact (b), or no workaround (c) always override deadlines (d), executives (e), and urgent requests (f).  
- **Non-Negotiable**: Even executives (e) or deadlines (d) cannot elevate priority beyond P0 if a/b/c apply.  
- **Ordered Evaluation**: Conditions must be evaluated in sequence (1 > 2 > 3).  
- **Workaround Existence**: A workaround (c false) negates customer impact (b) for priority calculation.  

Current observations and environment feedback always override this skill.