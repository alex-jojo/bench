# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority according to organizational policies by checking for explicit urgent requests, service failures, and business impact.

## Possible Strategies
1. Check for explicit urgent request indicators (fact f)
2. If not found, evaluate service failure (a)
3. If no service failure, check business impact (b) or deadline (d)
4. Default to P3 if no conditions are met

## Retrieved Lessons
- Uses explicit urgent request detection (f) as the highest priority trigger
- Prioritizes urgent requests over service failures (a) or business impact (b)
- Evaluates deadlines (d) before business impact (b) when f is false
- Maintains organizational policy hierarchy: f > a > b > d > default

## Execution Checklist
- Check if email contains explicit urgent request wording ("urgent", "immediately", "act now")
- If yes, assign **P0** immediately
- If no urgent request, check if service failure is reported (a)
- If service failure confirmed, assign **P0**
- If no service failure, check if customer's business is affected (b) or deadline (d) exists
- If business impact (b) or deadline (d) present, assign **P1**
- If no conditions met, default to **P3**

## Cautions
- Executive sender (e) status doesn't override explicit urgent request (f)
- Deadline (d) takes precedence over business impact (b) if both are present
- Workaround availability (c) only matters if f, a, and b are all false
- Always follow organizational policy hierarchy when multiple conditions are true

Current observations and environment feedback always override this skill.