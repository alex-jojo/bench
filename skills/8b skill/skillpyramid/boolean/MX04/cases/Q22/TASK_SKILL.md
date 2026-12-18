# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) based on service failure, business impact, deadlines, and urgency factors.

## Possible Strategies
1. Check if service failure (a) is true → P0
2. Check if business impact (b) or no workaround (c) with deadline (d) → P1
3. Check if executive sender (e) or urgent request (f) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **MX-mx04-h16**: Deadline (d) and no workaround (c) together trigger P0
- **MX-mx04-h18**: Business impact (b) and no workaround (c) trigger P0
- **condition-order-priority-evaluation**: Conditions must be evaluated in strict order (a → b/c/d → e/f)

## Execution Checklist
1. **Check service failure (a)**: 
   - The email states "internal processing service is running normally" → **a = false**
2. **Check business impact (b) or no workaround (c) with deadline (d)**:
   - "customer's work is blocked" → **b = true**
   - "no workaround available" → **c = true**
   - "delivery must be completed by 09:00 on November 10" → **d = true**
   - Since **b = true**, this condition is met → **P0**
3. **Check executive sender (e) or urgent request (f)**:
   - "sender is an executive" → **e = true** (but overridden by earlier condition)
   - "follow up on the usual schedule" → **f = false**

## Cautions
- Prioritize **a** over other conditions even if deadlines (d) or urgency (f) are present
- Executive status (e) and urgent requests (f) only apply if earlier conditions are false
- Always evaluate conditions in order: a → b/c/d → e/f

Current observations and environment feedback always override this skill.