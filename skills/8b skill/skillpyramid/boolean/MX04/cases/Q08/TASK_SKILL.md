# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failure, customer impact, deadlines, and urgency factors.

## Possible Strategies
1. Check for service failure (a) or customer business impact (b) first
2. If no service failure, check for no workaround (c) or deadline (d)
3. If none of the above, check for executive sender (e) or urgent request (f)
4. Default to P3 if all conditions are false

## Retrieved Lessons
- **MX-mx04-h14**: Service failure (a) directly triggers P0, overriding other factors
- **MX-mx04-h16**: Deadline (d) with no workaround (c) triggers P0
- **MX-mx04-h04**: No conditions met defaults to P3
- **MX-mx04-h18**: Customer impact (b) with no workaround (c) triggers P0

## Execution Checklist
1. **Check service failure (a)**: 
   - Is the email reporting a service failure? 
   - If yes → **P0**
2. **Check customer impact (b) or no workaround (c) or deadline (d)**: 
   - Is the customer's business affected or is there no workaround or a deadline? 
   - If yes → **P1**
3. **Check executive sender (e) or urgent request (f)**: 
   - Is the sender an executive or is there an urgent request? 
   - If yes → **P2**
4. **Default**: 
   - If none of the above conditions are met → **P3**

## Cautions
- Conditions must be evaluated in strict order
- Avoid assuming missing facts from previous conditions
- Ensure deadline (d) and urgency (f) are distinct factors
- Executive status (e) only matters if earlier conditions are false
- Workaround availability (c) is critical for P1/P0 determination

Current observations and environment feedback always override this skill.