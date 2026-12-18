# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, and urgency factors as defined by organizational policy.

## Possible Strategies
1. Evaluate conditions in strict order: 
   - First check if service failure (a) or business impact (b) or (no workaround (c) AND deadline (d)) 
   - If true, assign **P0**
   - If not, check if sender is executive (e) or urgent request (f) → assign **P1**
   - If not, check for stated deadline (d) → assign **P2**
   - Default to **P3** if all conditions fail

## Retrieved Lessons
- **MX-mx04-h14**: Service failure (a), business impact (b), no workaround (c), urgent request (f) → P0
- **MX-mx04-h16**: (c AND d) → P0
- **MX-mx04-h18**: (a AND b) OR c → P0
- **MX-mx04-h04**: No conditions met → P3
- **condition-order-priority-evaluation**: Conditions must be evaluated in strict order (a → b/c/d → e/f)

## Execution Checklist
1. **Check for service failure (a)**: 
   - Email states "internal processing service is running normally" → **a = false**
2. **Check for business impact (b) or (no workaround (c) AND deadline (d))**: 
   - "Customer has confirmed their work is blocked" → **b = true**
   - "No workaround available" → **c = true**
   - No deadline mentioned → **d = false**
   - Since **b = true**, condition 1 is satisfied → **P0**
3. **Verify no higher-priority condition overrides**: 
   - No deadline (d = false) or executive sender (e = false) to override
4. **Final Decision**: **P0** (highest priority)

## Cautions
- Ensure conditions are evaluated in strict order; deadline (d) only triggers P2 if prior conditions fail
- Executive sender (e) or urgent request (f) are secondary factors
- Always prioritize service failures (a) or business impact (b) over other factors
- Default to P3 only when all conditions (a, b, c, d, e, f) are false

Current observations and environment feedback always override this skill.