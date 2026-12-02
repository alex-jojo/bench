# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assess the urgency of an email based on service status, customer impact, workaround availability, and sender role.

## Possible Strategies
Evaluate conditions in order of service failure (a), customer impact (b), and workaround unavailability (c). If none apply, default to P3. Urgent requests (f) and executive roles (e) influence priority only if earlier conditions are false.

## Retrieved Lessons
- **c (no workaround available)** → P1 (MX-mx03-h04)
- **e (executive)** → P0 (MX-mx03-h01)
- **f (urgent request)** → P0 (MX-mx03-h02)
- **a (service failure)** → P0 (MX-mx03-h16)
- **c (no workaround)** → P3 (MX-mx03-h15)

## Execution Checklist
1. **Check for service failure (a):** The email states the internal service is running normally → **a = false**.
2. **Check for customer business impact (b):** The customer confirmed their work is blocked → **b = true**.
3. **Check for no workaround (c):** A workaround is available → **c = false**.
4. **Check for urgent request (f):** The sender explicitly requests immediate action → **f = true**.
5. **Check for executive role (e):** Sender is a Project Specialist → **e = false**.
6. **Check for deadline (d):** No deadline mentioned → **d = false**.

**Decision:** The first true condition is **b (customer affected)**, so the priority is **P1**.

## Cautions
- Conditions must be evaluated in strict order. Urgent requests (f) and executive roles (e) only override defaults if earlier conditions are false.
- The presence of multiple true conditions (e.g., b and f) does not change the priority determined by the first true condition.
- Always prioritize the first true condition in the evaluation sequence.