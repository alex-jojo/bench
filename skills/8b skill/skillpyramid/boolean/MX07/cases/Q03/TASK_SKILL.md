# Email Priority Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines email priority by evaluating urgent requests, service failures, and other factors using atomic skills.

## Possible Strategies
1. Check for explicit urgent request (f) using `detect-explicit-urgent-request` skill
2. If not urgent, evaluate service failure (a) directly for P0
3. If service failure not present, check customer impact (b) or no workaround (c) for P1
4. If none of the above, check for deadline (d) for P2
5. Default to P3 if no conditions apply

## Retrieved Lessons
- **detect-explicit-urgent-request**: Identifies urgent request indicators (f) for P0 trigger
- **priority-evaluator**: Prioritizes service failures (a) over other conditions
- **mx-mx07-h09**: Evaluates service failure (a) as P0, business impact (b) as P1, and deadlines (d) as P2

## Execution Checklist
1. **Check for explicit urgent request (f)**: 
   - Analyze email for words like "urgent", "immediately", or "act now"
   - If found, assign **P0** immediately
2. **Evaluate service failure (a)**: 
   - Confirm service failure mentioned in email
   - If true, assign **P0**
3. **Check customer impact (b) or no workaround (c)**: 
   - Verify if customer business is affected or no workaround exists
   - If true, assign **P1**
4. **Check for deadline (d)**: 
   - Identify any stated completion deadline
   - If present, assign **P2**
5. **Default to P3**: 
   - If none of the above conditions apply, assign **P3**

## Cautions
- Explicit urgent request (f) always overrides other conditions
- Service failure (a) takes precedence over customer impact (b) and deadlines (d)
- Deadline (d) is secondary to urgent requests (f) and service failures (a)
- Executive sender (e) is not a priority factor unless combined with other conditions

Current observations and environment feedback always override this skill.