# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0-P3** priority based on service failure, executive sender, business impact, deadlines, and urgent requests per organizational policy.

## Possible Strategies
1. Check for executive sender (e) or service failure (a) first - triggers **P0**
2. If not, evaluate business impact (b) or deadline (d) - assigns **P1**
3. Check for no workaround (c) - assigns **P2**
4. Default to **P3** if none apply

## Retrieved Lessons
- **executive-or-service-failure-p0**: Executive sender (e) or service failure (a) triggers **P0**
- **mx-mx09-h02**: Executive/service failure conditions take precedence over all other factors
- **mx09-h17-deadline-priority**: Deadlines default to **P2** unless overridden by executive/service failure

## Execution Checklist
1. **Check sender role**: Confirm sender is "Chief Operating Officer" (e)
2. **Verify service failure**: Confirm "internal processing service has failed" (a)
3. **Evaluate urgency**: Confirm no explicit urgent request ("follow up on usual schedule" = f false)
4. **Check for deadline**: Confirm no stated deadline ("no delivery date or completion deadline" = d false)
5. **Assess business impact**: Confirm customer work is blocked (b true)
6. **Check workaround**: Confirm no workaround available (c true)
7. **Assign priority**: 
   - **P0** for executive (e) or service failure (a)
   - **P1** for deadline (d) or urgent request (f)
   - **P2** for business impact (b) or no workaround (c)
   - **P3** as default

## Cautions
- Assumes email content accurately reflects service status and business impact
- Ignores implicit urgency in non-explicit requests
- Prioritizes executive/service failure over all other factors
- "Follow up on usual schedule" indicates no urgent request (f false)

Current observations and environment feedback always override this skill.