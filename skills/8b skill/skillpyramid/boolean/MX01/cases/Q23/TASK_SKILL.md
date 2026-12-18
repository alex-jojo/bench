# Email Priority Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a structured condition hierarchy that prioritizes urgency, deadlines, and critical factors over other considerations.

## Possible Strategies
1. **Check for explicit urgency (f)**: If the email contains "urgent request" or similar phrasing, assign **P0**
2. **Check for stated deadlines (d)**: If a deadline is explicitly mentioned and no urgency is present, assign **P0**
3. **Check for no workaround (c)**: If no workaround exists and previous conditions are false, assign **P0**
4. **Check for executive sender (e)**: If the sender is an executive and previous conditions are false, assign **P1**
5. **Check for customer impact (b)**: If the customer's business is affected and previous conditions are false, assign **P1**
6. **Check for service failure (a)**: If a service failure is reported and previous conditions are false, assign **P2**
7. **Default to P3**: If none of the above conditions apply, assign **P3**

## Retrieved Lessons
- **Urgency (f)** always overrides all other conditions (e.g., deadlines or business impact)
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent
- **Executive status (e)** only applies when higher-priority conditions are false
- **Customer impact (b)** and **service failures (a)** are tertiary considerations
- **P3** is the default only when no conditions are met

## Execution Checklist
1. **Check for explicit urgency (f)**: 
   - Look for phrases like "urgent request", "act immediately", or "please act immediately"
   - In this case, the email states: "This is urgent. Please act immediately and reply as soon as possible" → **f = true**
2. **Verify deadlines (d)**: 
   - Check for explicit timeframes (e.g., "by 09:00 on November 10")
   - Deadline is stated → **d = true**
3. **Confirm no workaround (c)**: 
   - Look for "no workaround available" or similar statements
   - Email states: "There is currently no workaround available" → **c = true**
4. **Check executive sender (e)**: 
   - Verify sender role (e.g., "executive", "manager")
   - Sender is "Project Specialist" → **e = false**
5. **Check customer impact (b)**: 
   - Look for business disruption descriptions (e.g., "work is blocked")
   - Customer work is blocked → **b = true**
6. **Check service failure (a)**: 
   - Identify system outage reports (e.g., "service has failed")
   - Internal processing service failed → **a = true**

## Cautions
- **Urgency (f)** takes precedence over all other conditions, including deadlines (d)
- **Deadlines (d)** and **no workaround (c)** are secondary triggers only when **f** is absent
- **P0** applies when **f**, **d**, or **c** is explicitly stated
- **P3** is the default only when none of the conditions apply

Current observations and environment feedback always override this skill.