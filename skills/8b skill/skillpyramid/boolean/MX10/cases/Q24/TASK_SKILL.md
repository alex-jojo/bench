# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, and workaround availability, with P0 being the most urgent.

## Possible Strategies
1. **Check for service failure (a)**: If true, assign **P0**.
2. **If no service failure, check customer impact (b)**: If true, assign **P0**.
3. **If no service failure or customer impact, check for no workaround (c)**: If true, assign **P2**.
4. **Default to P3** if none of the above conditions are met.

## Retrieved Lessons
- **MX-mx10-h06**: Service failure (a) directly triggers **P0**, overriding other factors.
- **MX-mx10-h03**: Executive sender (e) and urgent request (f) elevate priority but do not override service failure (a).
- **MX-mx10-h20**: Urgent request (f) and deadline (d) increase priority but are secondary to service failure (a).

## Execution Checklist
1. **Check if service failure (a) is reported**:
   - If true, **assign P0**.
2. **If no service failure, check if customer business is affected (b)**:
   - If true, **assign P0**.
3. **If no service failure or customer impact, check if no workaround (c) exists**:
   - If true, **assign P2**.
4. **If all conditions are false, default to P3**.

## Cautions
- **Service failure (a)** always takes precedence over other conditions.
- **Urgent request (f)** and **deadline (d)** are secondary factors unless service failure is confirmed.
- **Executive sender (e)** does not override service failure (a) or customer impact (b).

Current observations and environment feedback always override this skill.