# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, urgency, and other factors.

## Possible Strategies
1. Check for service failure (a) first, as it triggers highest priority (P0)
2. If no service failure, check if customer business is affected (b) for P1
3. If no business impact, check for no workaround (c) for P2
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **MX-mx10-h09**: No workaround (c) and deadline (d) without executive sender (e) or urgent request (f) defaults to P3
- **MX-mx10-h03**: Customer impact (b) and no workaround (c) typically map to P2 despite urgency (f)
- **MX-mx10-h20**: Explicit urgent request (f) or deadline (d) overrides other factors for P0
- **MX-mx10-h06**: Service failure (a) directly triggers P0 regardless of other factors
- **MX-mx10-h12**: No workaround (c) or urgent request (f) maps to P2

## Execution Checklist
1. **Check service failure (a)**: 
   - Is the email reporting a service failure? 
   - If yes → **P0**
2. **Check business impact (b)**: 
   - Is the customer's business affected? 
   - If yes → **P1**
3. **Check no workaround (c)**: 
   - Is there no workaround available? 
   - If yes → **P2**
4. **Default**: 
   - If none of the above → **P3**

## Cautions
- Always evaluate conditions in strict order (a → b → c)
- Urgent requests (f) and deadlines (d) are secondary factors unless explicitly stated
- Executive sender (e) is not explicitly mentioned in this case
- Avoid assuming deadline (d) or urgency (f) override other conditions unless explicitly stated

Current observations and environment feedback always override this skill.