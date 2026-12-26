# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadline, executive sender, and urgent requests using organizational policy.

## Possible Strategies
1. Check if service failure (a) is reported
2. Determine if customer business is affected (b)
3. Verify if no workaround (c) is available
4. Identify if a deadline (d) is specified
5. Confirm if sender is an executive (e)
6. Check for explicit urgent request (f)

## Retrieved Lessons
- **mx-mx02-h06**: Prioritize based on service failure (a), customer impact (b), and workaround availability (c). If (a AND b), assign P0. If (c), assign P2. Default to P3.
- **priority-determinant-e-d**: Executive sender (e) and deadline (d) override other conditions. If e is true → P1. If d is true → P1. If both e and d → P0. Default → P3.
- **mx-mx02-h11**: Customer impact (b) and service failure (a) trigger P0. However, this only applies when both conditions are explicitly confirmed.
- **mx-mx02-h05**: Deadline (d) and urgent request (f) together trigger P2 override.

## Execution Checklist
1. **Check service failure (a)**: 
   - Email states "internal processing service is running normally" → **a = false**
2. **Check customer impact (b)**: 
   - "customer has confirmed their work is blocked" → **b = true**
3. **Check no workaround (c)**: 
   - "workaround is available" → **c = false**
4. **Check deadline (d)**: 
   - "delivery must be completed by 09:00 on November 10" → **d = true**
5. **Check executive sender (e)**: 
   - "sender is Chief Operating Officer" → **e = true**
6. **Check urgent request (f)**: 
   - "This is urgent. Please act immediately" → **f = true**

**Priority Logic**:
- Condition **b = true** (customer impact) is evaluated first in the priority hierarchy.
- Since **a = false**, the (a AND b) condition is false.
- **c = false**, so no P2 override.
- **e = true** (executive sender) triggers P1 via `priority-determinant-e-d`.
- **d = true** (deadline) would normally trigger P1, but **e = true** takes precedence.
- **f = true** (urgent request) would trigger P2 if both d and f are true, but **e = true** overrides this.

## Cautions
- **Condition order matters**: b (customer impact) takes precedence over d (deadline) and e (executive sender) when both are true.
- **Executive override**: e = true always triggers P1, even if other conditions like d or f are true.
- **Urgent request (f)** only triggers P2 if both d and f are true, which is not the case here.
- **Deadline (d)** alone triggers P1, but e = true overrides this.

Current observations and environment feedback always override this skill.