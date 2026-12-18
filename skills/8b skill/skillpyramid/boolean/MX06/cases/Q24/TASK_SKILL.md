# Email Priority Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender urgency according to organizational policy.

## Possible Strategies
1. Check for explicit service failure (a) - assign P0 immediately
2. If no service failure, check for customer impact (b) + no workaround (c) - assign P0
3. If no deadline (d), check for executive sender (e) or urgent request (f) - assign P0
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **Service failure (a)** always triggers P0 (from service-failure-p0 and priority-assignment-service-failure)
- **Customer impact (b) + no workaround (c)** combination triggers P0 (from priority-assignment-service-failure)
- **Executive sender (e) or urgent request (f)** can trigger P0 if higher conditions are false (from mx-mx06-h07)
- **Deadline (d)** only matters if higher conditions are false (from mx-mx06-h03)

## Execution Checklist
1. **Check for service failure (a):** 
   - Look for explicit statements like "service failure," "system downtime," or "outage"
   - In this email: "internal processing service has failed and has not yet recovered" ✅

2. **Verify customer impact (b) and no workaround (c):** 
   - Check if customer business is affected and no workaround exists
   - In this email: Customer work is unaffected (b = false) ❌

3. **Identify stated deadlines (d):** 
   - Look for explicit completion dates or time constraints
   - In this email: No deadline mentioned ❌

4. **Confirm executive sender (e) or urgent request (f):** 
   - Check sender role and explicit urgency requests
   - In this email: Sender is executive (e = true) and "This is urgent" (f = true) ✅

## Cautions
- **Service failure (a) always overrides other conditions** even if deadline (d) or urgency (f) is present
- **Executive sender (e) and urgent request (f) only trigger P0 if higher conditions are false**
- **Customer impact (b) must be explicitly stated** - "customer work is unaffected" negates b
- **No workaround (c) must be explicitly confirmed** - "no workaround available" confirms c

Current observations and environment feedback always override this skill.