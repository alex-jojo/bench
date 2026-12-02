# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure, customer impact, deadlines, sender role, and urgency according to organizational policy.

## Possible Strategies
1. Check for service failure (a), customer impact (b), or no workaround (c) first
2. If none apply, evaluate deadlines (d) or executive sender (e)
3. Finally, check for explicit urgent requests (f)
4. Default to P3 if no conditions apply

## Retrieved Lessons
- **priority-assignment-conditions**: Use structured condition evaluation with strict order (a > b > c > d > e > f)
- **mx-mx09-h16**: Customer impact (b) with workaround (c) defaults to P3
- **mx-mx09-h03**: Executive sender (e) or urgent request (f) triggers P2 if higher conditions are absent
- **mx-mx09-h14**: Service failure (a) always takes precedence over other factors

## Execution Checklist
1. **Check Condition 1**: Is there a service failure (a)?  
   - Email states: "internal processing service has failed and has not yet recovered" → **a = true**
2. **Check Condition 2**: Is customer business affected (b)?  
   - Email states: "customer has confirmed that their work is proceeding normally" → **b = false**
3. **Check Condition 3**: Is workaround unavailable (c)?  
   - Email states: "workaround is available" → **c = false**
4. **Check Condition 4**: Is there a deadline (d)?  
   - Email states: "no delivery date or completion deadline" → **d = false**
5. **Check Condition 5**: Is sender an executive (e)?  
   - Email states: "Chief Operating Officer" → **e = true**
6. **Check Condition 6**: Is urgent action requested (f)?  
   - Email states: "Please follow up on the usual schedule" → **f = false**

## Cautions
- **Absolute Priority**: Service failure (a) overrides all other conditions
- **Executive Override**: Executive sender (e) only triggers if a/b/c are false
- **Deadline vs Urgency**: Deadline (d) is separate from urgent request (f)
- **Workaround Importance**: Available workaround (c) prevents P0 even if b is true

Current observations and environment feedback always override this skill.