# Priority Determination via Condition-Based Ordering

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority based on a predefined condition hierarchy that prioritizes urgency, deadlines, and critical factors over other considerations.

## Possible Strategies
Evaluate conditions in order of urgency (f > d > c > e > b > a) to assign priority. If none apply, default to P3.

## Retrieved Lessons
- **Urgency (f)** always overrides all other conditions.
- **Deadlines (d)** and **no workaround (c)** are secondary triggers when urgency is absent.
- **Executive status (e)** only applies when higher-priority conditions are false.
- **Customer impact (b)** and **service failures (a)** are tertiary considerations.
- **P3** is the default only when no conditions are met.

## Execution Checklist
1. **Check for explicit urgency (f)**: Does the email request urgent action? If yes → **P0**.
2. **Check for stated deadlines (d)**: Is a deadline explicitly mentioned? If yes → **P0**.
3. **Check for no workaround (c)**: Is a workaround unavailable? If yes → **P0**.
4. **Check for executive sender (e)**: Is the sender an executive? If yes → **P1**.
5. **Check for customer impact (b)**: Is the customer's business affected? If yes → **P1**.
6. **Check for service failure (a)**: Is a service failure reported? If yes → **P2**.
7. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Cautions
- Ensure conditions are evaluated in order; avoid assuming missing facts from the email content.
- **P0** requires explicit urgency, deadlines, or no workaround.
- **P1** applies to executives or customer impact without higher-priority conditions.
- **P2** is for service failures without higher-priority conditions.
- **P3** is the default for non-urgent, non-critical emails.

Current observations and environment feedback always override this skill.