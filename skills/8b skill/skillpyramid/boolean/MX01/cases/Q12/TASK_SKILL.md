# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, and sender authority using a structured condition hierarchy.

## Possible Strategies
1. Check for explicit urgent requests (f) first, as they override all other conditions.
2. If no urgency, evaluate stated deadlines (d) next.
3. If no deadline, check for no workaround (c).
4. If none of the above, assess executive sender (e) or customer impact (b).
5. Finally, consider service failures (a) and default to P3 if no conditions apply.

## Retrieved Lessons
- **Urgent requests (f)** always trigger **P0**, overriding deadlines (d), no workaround (c), and executive status (e).
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent.
- **Executive senders (e)** or **customer impact (b)** assign **P1** if higher-priority conditions are false.
- **Service failures (a)** assign **P2** if all higher conditions are false.
- **P3** is the default when no conditions apply.

## Execution Checklist
1. **Check for explicit urgency (f)**: Look for phrases like "urgent request" or "act immediately."  
   - *Example*: "This is urgent. Please act immediately" → **P0**.

2. **Verify stated deadlines (d)**: Identify explicit timeframes (e.g., "delivery must be completed by 09:00 on November 10").  
   - *Example*: Deadline stated → **P0** if no urgency.

3. **Confirm no workaround (c)**: Check for "no alternative solutions" or similar phrasing.  
   - *Example*: "No workaround is available" → **P0** if no urgency or deadline.

4. **Identify executive sender (e)**: Confirm sender role (e.g., "Chief Operating Officer").  
   - *Example*: Executive sender → **P1** if no higher conditions.

5. **Assess customer impact (b)**: Look for business disruption descriptions.  
   - *Example*: "Customer work is unaffected" → **P1** if no higher conditions.

6. **Detect service failure (a)**: Identify system outage reports.  
   - *Example*: "Internal processing service has failed" → **P2** if no higher conditions.

7. **Default to P3**: If none of the above apply, assign **P3**.

## Cautions
- **Urgency (f)** always overrides deadlines (d), no workaround (c), and executive status (e).
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent.
- **Executive status (e)** only applies when higher-priority conditions are false.
- **Customer impact (b)** and **service failures (a)** are tertiary considerations.
- **P3** is the default only when no conditions are met.

Current observations and environment feedback always override this skill.