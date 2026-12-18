# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and urgency factors according to organizational policy.

## Possible Strategies
1. Check for service failure (a) first - if true, assign P0
2. If no service failure, check for business impact (b) and no workaround (c), or deadline (d) - if true, assign P1
3. If previous conditions false, check for executive sender (e) or urgent request (f) - if true, assign P2
4. Default to P3 if all conditions are false

## Retrieved Lessons
- **MX-mx04-h16**: Deadline (d) and no workaround (c) together trigger P0
- **MX-mx04-h18**: Service failure (a) with business impact (b) or no workaround (c) triggers P0
- **MX-mx04-h04**: Default to P3 when no conditions apply
- **condition-order-priority-evaluation**: Conditions must be evaluated in strict order (a → b/c/d → e/f)

## Execution Checklist
1. **Check service failure (a)**: 
   - Is the email reporting a service failure? 
   - If yes → **P0**
2. **Check business impact (b) and no workaround (c), or deadline (d)**: 
   - If customer business is affected (b) and no workaround (c), or deadline (d) is stated → **P1**
3. **Check executive sender (e) or urgent request (f)**: 
   - If sender is executive (e) or urgent request (f) is explicitly stated → **P2**
4. **Default**: 
   - If all conditions are false → **P3**

## Cautions
- Executive status (e) and urgent requests (f) only override if earlier conditions are false
- Deadline (d) is secondary to service failure (a) and business impact (b)
- Workaround availability (c) affects multiple conditions
- Always prioritize service failure (a) over other factors

Current observations and environment feedback always override this skill.