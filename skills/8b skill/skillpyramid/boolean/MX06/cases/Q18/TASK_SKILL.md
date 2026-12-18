# Email Priority Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) based on service failure, customer impact, deadlines, or executive urgency using ordered conditions.

## Possible Strategies
1. **Check for service failure (a):** Explicit mention of service failure (e.g., "internal processing service has failed")
2. **Check for customer impact with no workaround (b AND c):** Customer business blocked (b) and no workaround available (c)
3. **Check for deadline/urgency/executive (d OR e OR f):** Deadline stated (d), executive sender (e), or urgent request (f)
4. **Default to P3** if none of the above conditions are met

## Retrieved Lessons
- **Service failure (a) always overrides other conditions** (priority-assignment-service-failure)
- **Deadline (d) only overrides if all prior conditions are false** (mx-mx06-h14)
- **Executive sender (e) and urgent request (f) are separate factors** (mx-mx06-h03)

## Execution Checklist
1. **Check for service failure (a):** 
   - Look for phrases like "service failure," "system downtime," or "outage"
   - In this email: "internal processing service has failed" → **a = true**
2. **Check for customer impact with no workaround (b AND c):** 
   - Confirm customer business is blocked (b) and no workaround exists (c)
   - In this email: "customer has confirmed that their work is blocked" (b = true), "workaround is available" (c = false) → **b AND c = false**
3. **Check for deadline/urgency/executive (d OR e OR f):** 
   - Deadline stated (d): "delivery must be completed by 09:00 on November 10" → **d = true**
   - Executive sender (e): "sender is an executive" → **e = false**
   - Urgent request (f): "request to follow the usual schedule" → **f = false**
   - **d = true** but **a = true** already
4. **Default:** If none of the above, assign P3

## Cautions
- **Service failure (a) always takes precedence** over deadlines (d), urgency (f), or executive status (e)
- **Deadline (d) only overrides** if all prior conditions (a, b AND c) are false
- **Urgent request (f)** is explicitly denied by "request to follow the usual schedule"

Current observations and environment feedback always override this skill.