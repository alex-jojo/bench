# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failure, business impact, deadlines, and urgency factors in a structured order.

## Possible Strategies
1. Check for service failure (a) or business impact (b)
2. Verify no workaround (c) and deadline (d)
3. Confirm executive sender (e) or urgent request (f)
4. Default to P3 if all conditions fail

## Retrieved Lessons
- When all service failure (a), business impact (b), and no workaround (c) are false, default to P3 (MX-mx04-h04)
- Deadline (d) and no workaround (c) together trigger P0 (MX-mx04-h16)
- Service failure (a) with business impact (b) or no workaround (c) triggers P0 (MX-mx04-h18)
- Conditions must be evaluated in strict order (a → b/c/d → e/f) (condition-order-priority-evaluation)

## Execution Checklist
1. **Check service failure (a)**: Is the email reporting a service failure?  
   - Email states: "internal processing service is running normally" → **a = false**

2. **Check business impact (b) and no workaround (c)**: Is the customer's business affected and is there no workaround?  
   - Email states: "customer's work is proceeding normally" → **b = false**  
   - Email states: "no workaround available" → **c = true**  
   - Condition (b AND c) = **false**

3. **Check deadline (d)**: Is there a stated deadline?  
   - Email states: "no delivery date or completion deadline" → **d = false**  
   - Condition (c AND d) = **false**

4. **Check executive sender (e) or urgent request (f)**: Is the sender an executive or requesting urgent action?  
   - Sender role: "Project Specialist" → **e = false**  
   - Email states: "follow up on the usual schedule" → **f = false**  
   - Condition (e OR f) = **false**

5. **Default**: If all conditions are false, assign P3  
   - All conditions (a, b/c/d, e/f) are false → **Priority = P3**

## Cautions
- Conditions must be evaluated in strict order (a → b/c/d → e/f)
- Default P3 only when all conditions fail
- Executive status (e) and urgent request (f) are secondary factors
- Deadline (d) and urgent request (f) are only considered if earlier conditions are false

Current observations and environment feedback always override this skill.