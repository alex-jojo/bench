# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on urgency, deadlines, sender authority, and service impact according to organizational policy.

## Possible Strategies
1. **Check for explicit urgency (f)**: If the email contains "urgent request" or similar phrasing, assign **P0**.
2. **Check for stated deadlines (d)**: If a deadline is explicitly mentioned and urgency is absent, assign **P0**.
3. **Check for no workaround (c)**: If no workaround exists and higher-priority conditions are false, assign **P0**.
4. **Check for executive sender (e)**: If the sender is an executive and higher-priority conditions are false, assign **P1**.
5. **Check for customer impact (b)**: If the customer's business is affected and higher-priority conditions are false, assign **P1**.
6. **Check for service failure (a)**: If a service failure is reported and higher-priority conditions are false, assign **P2**.
7. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Retrieved Lessons
- **Urgency (f)** always overrides all other conditions (e.g., deadlines or business impact).
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent.
- **Executive status (e)** only applies when higher-priority conditions are false.
- **Customer impact (b)** and **service failures (a)** are tertiary considerations.
- **P3** is the default only when no conditions are met.

## Execution Checklist
1. **Identify urgency (f)**: Look for phrases like "urgent request" or "act immediately."
2. **Check for deadlines (d)**: Confirm explicit timeframes in the email body.
3. **Determine workaround availability (c)**: Note if the email states "no alternative solutions."
4. **Verify sender role (e)**: Confirm if the sender is an executive (e.g., "Chief Operating Officer").
5. **Assess customer impact (b)**: Check if the email mentions business disruption.
6. **Confirm service failure (a)**: Identify system outage reports or processing errors.
7. **Assign priority**: Follow the ordered hierarchy (f > d > c > e > b > a) to select the highest applicable priority.

## Cautions
- **Urgency (f)** must be explicitly stated in the email body.
- **Deadlines (d)** and **no workaround (c)** are only used when urgency is absent.
- **Executive status (e)** does not override urgency (f) or deadlines (d).
- **P3** should only be used for non-urgent, non-critical emails with no service failures or customer impact.

Current observations and environment feedback always override this skill.