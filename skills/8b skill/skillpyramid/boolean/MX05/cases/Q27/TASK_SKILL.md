# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure (a), executive sender (e), and deadline (d) conditions in sequence. Assign P0 if any of these conditions are met, otherwise use the default.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If no service failure, check if the sender is an executive (e). If true, assign P0.
3. If no service failure or executive sender, check if a deadline (d) is stated. If true, assign P1.
4. Default to P3 if none of the above conditions apply.

## Retrieved Lessons
- **mx-mx05-h05**: Service failure (a) triggers P0 priority immediately.
- **mx05-h08-priority-evaluation**: Executive sender (e) influences priority when service failure is not confirmed.
- **mx05-h15-priority-evaluation**: Deadline (d) affects priority when prior conditions are false.

## Execution Checklist
- **Check for service failure (a)**: "internal processing service has failed" → **True**
- **Check for executive sender (e)**: "Chief Operating Officer" → **True** (but service failure already triggers P0)
- **Check for deadline (d)**: "delivery must be completed by 09:00 on November 10" → **True** (but service failure takes precedence)
- **Default to P3**: Not applicable since service failure is confirmed

## Cautions
- Prioritize service failure (a) over all other conditions.
- Ensure deadline (d) only triggers if prior conditions are false.
- Verify executive sender (e) status when service failure is not confirmed.

Current observations and environment feedback always override this skill.