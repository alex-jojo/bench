# Priority Determination via Condition-Based Ordering

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority based on a predefined condition hierarchy that prioritizes urgency, deadlines, and critical factors over other considerations.

## Possible Strategies
1. **Check for explicit urgency (f)**: If the email contains "urgent request" or similar phrasing, assign **P0**.
2. **Check for stated deadlines (d)**: If a deadline is explicitly mentioned and no urgency is present, assign **P0**.
3. **Check for no workaround (c)**: If no workaround exists and previous conditions are false, assign **P0**.
4. **Check for executive sender (e)**: If the sender is an executive and previous conditions are false, assign **P1**.
5. **Check for customer impact (b)**: If the customer's business is affected and previous conditions are false, assign **P1**.
6. **Check for service failure (a)**: If a service failure is reported and previous conditions are false, assign **P2**.
7. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Retrieved Lessons
- **Urgency (f)** always overrides all other conditions.
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent.
- **Executive status (e)** only applies when higher-priority conditions are false.
- **Customer impact (b)** and **service failures (a)** are tertiary considerations.
- **P3** is the default only when no conditions are met.

## Execution Checklist
- **Check for explicit urgency (f)**: Look for phrases like "urgent request" or "act immediately."
- **Check for stated deadlines (d)**: Identify explicit timeframes in the email.
- **Check for no workaround (c)**: Confirm if the email states "no alternative solutions."
- **Check for executive sender (e)**: Verify the sender's role (e.g., "Chief Operating Officer").
- **Check for customer impact (b)**: Assess if the customer's business is affected.
- **Check for service failure (a)**: Determine if a system outage or failure is reported.
- **Default to P3**: If none of the above conditions apply, assign **P3**.

## Cautions
- **Urgency (f)** always takes precedence over deadlines (d) and other conditions.
- Avoid prioritizing **P0** for non-urgent emails unless **f**, **d**, or **c** is explicitly stated.
- Ensure deadlines (d) and no workaround (c) are only used when **f** is absent.
- **P3** is the default only when no conditions are met.

Current observations and environment feedback always override this skill.