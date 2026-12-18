# Priority Assignment from Email

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign email priority (P0-P3) based on service failure, customer impact, deadlines, and sender status using organizational policy conditions.

## Possible Strategies
Evaluate conditions in order: service failure (a) → customer impact (b) → no workaround (c) → deadline (d) → executive sender (e) → urgent request (f). Assign priority based on the first true condition.

## Retrieved Lessons
- **mx-mx10-h11**: P0 is assigned when both service failure (a) and customer impact (b) are confirmed.
- **condition-evaluation-for-priority-assignment**: Conditions must be evaluated in strict order (a → b → c → d → e → f). Service failure (a) takes precedence over all other conditions.
- **mx-mx10-h03**: Customer blockage (b) or no workaround (c) would trigger P2 if earlier conditions fail, but a true service failure (a) overrides this.

## Execution Checklist
1. **Check service failure (a)**: "internal processing service has failed" → **True**
2. **Check customer impact (b)**: "customer has confirmed their work is blocked" → **True**
3. **Check no workaround (c)**: "no workaround available" → **True**
4. **Check deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True**
5. **Check executive sender (e)**: "sender is Chief Operating Officer" → **True**
6. **Check urgent request (f)**: "This is urgent. Please act immediately" → **True**

## Cautions
- **Condition order is critical**: Service failure (a) takes precedence over all other conditions.
- **Executive status (e) and urgent request (f) do not override service failure (a)**.
- **Deadline (d) only matters if earlier conditions (a, b, c) are false**.

Current observations and environment feedback always override this skill.