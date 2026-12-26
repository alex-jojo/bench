# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0-P3) to emails based on service failure, business impact, deadlines, executives, and urgent requests.

## Possible Strategies
1. **Check for highest-priority conditions**: 
   - If **(a OR b OR c)** is true → **P0** (Service failure, business impact, or no workaround)
   - If **(d OR e)** is true → **P1** (Deadline or executive sender)
   - If **f** is true → **P2** (Explicit urgent request)
2. **Default**: If none of the above → **P3** (No critical conditions met)

## Retrieved Lessons
- **MX-mx05-h04**: Executive senders (e) and deadlines (d) elevate priority to P1 even if service failure (a) is present. However, service failure (a) overrides all other conditions if true.
- **MX-mx05-h06**: Deadlines (d) alone do not trigger P1 unless combined with other factors (e.g., executive involvement).
- **email-priority-determination-framework**: Conditions are evaluated in priority order: **(a/b/c) > (d/e) > f**. Urgent requests (f) override all conditions if present.

## Execution Checklist
- **Check for service failure (a)**: "internal processing service has failed" → **a = true**
- **Check for business impact (b) and no workaround (c)**: "customer's work is blocked" and "no workaround" → **b = true, c = true**
- **Check for deadline (d) or executive sender (e)**: "delivery must be completed by 09:00 on November 10" and "sender is an executive" → **d = true, e = true**
- **Check for urgent request (f)**: "Please follow up on the usual schedule" → **f = false**
- **Priority Decision**: 
   - **a = true** → **P0** (Service failure)
   - **d = true** and **e = true** → **P1** (Deadline + executive)
   - **Conflict Resolution**: Service failure (a) overrides all other conditions, including deadlines (d) and executive involvement (e). Thus, **P0** is the correct priority.

## Cautions
- **Condition Order**: Service failure (a) and business impact (b) take precedence over deadlines (d) and executives (e). 
- **Feedback Override**: Historical feedback indicates **P0** is incorrect in some cases, but this email explicitly reports a service failure (a), which should trigger **P0**. 
- **Urgent Requests**: If **f** were true, it would override all conditions, but it is not in this case.
- **Unresolved**: The interaction between **a** and **d/e** (e.g., if **d** alone suffices) requires further data, but **a** clearly triggers **P0** here.

Current observations and environment feedback always override this skill.