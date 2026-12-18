# Email Priority Determination via Condition-Based Ordering

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority based on a predefined condition hierarchy that prioritizes urgency, deadlines, and critical factors over other considerations.

## Possible Strategies
Evaluate conditions in order of urgency: explicit urgent request > deadline > no workaround > executive sender > business impact > service failure > default P3.

## Retrieved Lessons
- **Priority Determination via Condition-Based Ordering**: Use a structured hierarchy where urgency (f), deadlines (d), and critical factors (c) take precedence over executive status (e), customer impact (b), and service failures (a). Default to P3 if no conditions apply.
- **Handle Urgent Requests**: Explicit urgent requests (f) always override other conditions, assigning P0. Deadlines (d) and no workaround (c) are secondary triggers when urgency is absent.
- **Condition-Based Overrides**: When multiple conditions apply, the first true condition in the ordered hierarchy determines priority. For example, a deadline (d) overrides service failures (a) if both are present.

## Execution Checklist
1. **Check for explicit urgent request (f)**: If the email contains phrases like "urgent request" or "act immediately," assign **P0**.
2. **Check for stated deadlines (d)**: If a deadline is explicitly mentioned and no urgency is present, assign **P0**.
3. **Check for no workaround (c)**: If no workaround exists and previous conditions are false, assign **P0**.
4. **Check for executive sender (e)**: If the sender is an executive and higher conditions are false, assign **P1**.
5. **Check for customer impact (b)**: If the customer's business is affected and higher conditions are false, assign **P1**.
6. **Check for service failure (a)**: If a service failure is reported and higher conditions are false, assign **P2**.
7. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Cautions
- **Urgency (f)** always overrides all other conditions.
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent.
- **Executive status (e)** only applies when higher-priority conditions are false.
- **Customer impact (b)** and **service failures (a)** are tertiary considerations.
- **P3** is the default only when no conditions are met.

Current observations and environment feedback always override this skill.