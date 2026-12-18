# Email Priority Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority according to organizational policies by evaluating urgent requests, service failures, deadlines, and business impact.

## Possible Strategies
1. Check for explicit urgent request indicators (f) using detect-explicit-urgent-request
2. If no urgent request, evaluate service failure (a) for P0
3. If no service failure, check business impact (b) or no workaround (c) for P1
4. If no business impact/workaround issues, check for stated deadline (d) for P2
5. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **detect-explicit-urgent-request**: Identifies urgent request keywords that trigger P0
- **priority-evaluator**: Prioritizes service failures (a) and urgent requests (f) first
- **mx-mx07-h09**: Explicit urgent requests (f) override all other conditions
- **mx07-h05-priority**: Evaluates urgent requests (f) first, then customer impact/deadlines (P1)

## Execution Checklist
1. **Check for explicit urgent request (f)**: 
   - Look for phrases like "urgent", "immediately", "act now" in the email
   - If found, assign **P0** immediately
2. **Check service failure (a)**: 
   - Verify if the email reports a service failure
   - If true, assign **P0**
3. **Check business impact (b) or no workaround (c)**: 
   - Confirm if customer's work is affected or no workaround exists
   - If true, assign **P1**
4. **Check for stated deadline (d)**: 
   - Identify any specific deadline mentioned in the email
   - If present, assign **P2**
5. **Default to P3**: 
   - If none of the above conditions apply, assign **P3**

## Cautions
- Explicit urgent requests (f) always override other conditions
- Deadline (d) should be evaluated only if no urgent request or service failure is present
- Business impact (b) and no workaround (c) are secondary to urgent requests and service failures
- Ensure deadline dates are evaluated relative to current date for proper prioritization

Current observations and environment feedback always override this skill.