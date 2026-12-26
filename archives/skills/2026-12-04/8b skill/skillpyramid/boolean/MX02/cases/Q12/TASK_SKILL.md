# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) based on service failure, customer impact, deadlines, executive sender status, and urgent action requests.

## Possible Strategies
1. **Check for executive sender (e) or deadline (d)** using the priority-determinant-e-d skill
2. **Evaluate service failure (a) and customer impact (b)** if executive/deadline conditions are not met
3. **Check for no workaround (c)** as a secondary priority trigger
4. **Default to P3** if no conditions apply

## Retrieved Lessons
- **priority-determinant-e-d**: Executive senders (e) and deadlines (d) override other conditions, with both triggering P0
- **mx-mx02-h11**: Service failure (a) and customer impact (b) together trigger P0, but this email lacks customer impact
- **mx-mx02-h06**: No workaround (c) alone triggers P2, but this email has both service failure (a) and no workaround (c)

## Execution Checklist
1. **Check sender role**: Confirm sender is executive (e) - **Yes** (Chief Operating Officer)
2. **Check for deadline (d)**: Confirm stated deadline - **Yes** (November 10, 09:00)
3. **Check for urgent action (f)**: Confirm explicit urgent request - **Yes** ("This is urgent. Please act immediately")
4. **Check service failure (a)**: Confirm service failure - **Yes** ("internal processing service has failed")
5. **Check customer impact (b)**: Confirm business impact - **No** ("customer has confirmed their work is unaffected")
6. **Check no workaround (c)**: Confirm no workaround - **Yes** ("no workaround available")

## Cautions
- Executive sender (e) and deadline (d) both present → P0 override
- Urgent request (f) is secondary to e/d conditions
- Service failure (a) without customer impact (b) does not trigger P0
- No workaround (c) alone triggers P2 but is secondary to e/d conditions

Current observations and environment feedback always override this skill.