# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, business impact, deadlines, sender role, and urgency requests using organizational policy.

## Possible Strategies
1. Check for explicit urgency (f) - highest priority
2. Evaluate stated deadlines (d) if urgency is absent
3. Assess workaround availability (c) if urgency and deadlines are absent
4. Confirm executive sender status (e) if higher conditions are false
5. Determine business impact (b) if higher conditions are false
6. Identify service failures (a) if higher conditions are false
7. Default to P3 if none apply

## Retrieved Lessons
- **Urgency (f)** always overrides all other conditions (handle-urgent-requests)
- **Deadline (d)** and **no workaround (c)** are secondary triggers when urgency is absent (priority-determination-condition-based)
- **Executive sender (e)** only applies when higher-priority conditions are false (MX-mx01-h11)
- **Customer impact (b)** and **service failure (a)** are tertiary considerations (priority-determination-condition-based)

## Execution Checklist
1. **Check for explicit urgency (f):** 
   - Look for phrases like "urgent request" or "act immediately"
   - If true → **P0**
2. **Verify stated deadlines (d):** 
   - Identify explicit timeframes (e.g., "delivery by 09:00 on November 10")
   - If true → **P0** (only if f is false)
3. **Assess workaround availability (c):** 
   - Confirm if "no workaround" is stated
   - If true → **P0** (only if f/d are false)
4. **Confirm executive sender (e):** 
   - Check sender role (e.g., "Chief Operating Officer")
   - If true → **P1** (only if higher conditions are false)
5. **Determine business impact (b):** 
   - Identify if customer work is blocked or business is affected
   - If true → **P1** (only if higher conditions are false)
6. **Identify service failures (a):** 
   - Check for system outage or service disruption reports
   - If true → **P2** (only if higher conditions are false)
7. **Default to P3:** 
   - If none of the above conditions apply

## Cautions
- **Urgency (f)** always overrides all other conditions
- **Deadline (d)** and **no workaround (c)** are secondary triggers when urgency is absent
- **Executive status (e)** only applies when higher-priority conditions are false
- **Customer impact (b)** and **service failures (a)** are tertiary considerations
- **P3** is the default only when no conditions are met

Current observations and environment feedback always override this skill.