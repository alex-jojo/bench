# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on urgency, deadlines, business impact, and service failures using a structured condition hierarchy.

## Possible Strategies
1. **Check for explicit urgency (f)**: If the email contains "urgent request" or similar phrasing, assign **P0**.
2. **Check for stated deadlines (d)**: If a deadline is explicitly mentioned and no urgency is present, assign **P0**.
3. **Check for no workaround (c)**: If no workaround exists and previous conditions are false, assign **P0**.
4. **Check for executive sender (e)**: If the sender is an executive and previous conditions are false, assign **P1**.
5. **Check for customer impact (b)**: If the customer's business is affected and previous conditions are false, assign **P1**.
6. **Check for service failure (a)**: If a service failure is reported and previous conditions are false, assign **P2**.
7. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Retrieved Lessons
- **Urgency (f)** always overrides all other conditions (e.g., deadlines or business impact).
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent.
- **Executive status (e)** only applies when higher-priority conditions are false.
- **Customer impact (b)** and **service failures (a)** are tertiary considerations.
- **P3** is the default only when no conditions are met.

## Execution Checklist
1. **Identify urgency (f)**: Look for phrases like "urgent request," "act immediately," or "reply as soon as possible."  
   - *Example*: "This is urgent. Please act immediately and reply as soon as possible." → **f = true**.
2. **Check for deadlines (d)**: Confirm explicit timeframes (e.g., "delivery must be completed by 09:00 on November 10").  
   - *Example*: "delivery must be completed by 09:00 on November 10" → **d = true**.
3. **Determine no workaround (c)**: Verify if the email states "no alternative solutions" or "no workaround available."  
   - *Example*: "There is currently no workaround available for this request" → **c = true**.
4. **Verify executive sender (e)**: Confirm the sender's role (e.g., "Project Specialist" vs. "Executive").  
   - *Example*: Sender is "Project Specialist" → **e = false**.
5. **Assess business impact (b)**: Check if the customer's work is blocked or business operations are disrupted.  
   - *Example*: "The customer has confirmed that their work is blocked" → **b = true**.
6. **Confirm service failure (a)**: Identify reports of system outages or service disruptions.  
   - *Example*: "internal processing service is running normally" → **a = false**.

## Cautions
- **Urgency (f)** always takes precedence over deadlines (d), no workaround (c), or business impact (b).
- **Deadlines (d)** may override service failures (a) if explicitly stated but do not override urgency (f).
- **Executive status (e)** only elevates priority if higher-priority conditions (f, d, c) are absent.
- **P3** is the default only when no conditions (f, d, c, e, b, a) are met.
- Avoid prioritizing **P0** for non-urgent emails unless **f**, **d**, or **c** is explicitly stated.

Current observations and environment feedback always override this skill.