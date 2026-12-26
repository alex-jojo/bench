# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined email conditions in a specific order to assign a priority level (P0-P3) based on organizational rules.

## Possible Strategies
1. Check if service failure (a) and business impact (b) with no workaround (c) → P0
2. Check if deadline (d) and executive sender (e) → P0
3. Check if deadline (d) and urgent request (f) → P0
4. Check if executive sender (e) and urgent request (f) → P0
5. Check if service failure (a) and deadline (d) → P0
6. Check if service failure (a) and business impact (b) → P1
7. Check if urgent request (f) or no workaround (c) → P2
8. Check if deadline (d) or executive sender (e) → P1
9. Check if service failure (a) → P1
10. Check if business impact (b) → P1
11. Default to P3 if all conditions fail

## Retrieved Lessons
- From `email-priority-condition-evaluation`: Conditions must be evaluated in strict sequence, with P3 as the fallback when no conditions apply.
- From `MX-mx02-h10`: If an email contains both a deadline (d) and an explicit request for urgent action (f), prioritize as P0 even if service is functioning and a workaround exists.
- From `MX-mx02-h06`: The presence of both deadline (d) and urgent request (f) warrants P0, overriding other conditions.
- From `MX-mx02-h13`: When service failure (a), business impact (b), and executive urgency (e AND f) are true, even with a workaround available, priority is P1.
- From `MX-mx02-h20`: Urgent request (f) or no workaround (c) should trigger P2 unless higher conditions are met.

## Execution Checklist
1. **Check for P0 conditions in order**:
   - If service failure (a), business impact (b), and no workaround (c) are all true → P0
   - Else if deadline (d) and executive sender (e) are both true → P0
   - Else if deadline (d) and urgent request (f) are both true → P0
   - Else if executive sender (e) and urgent request (f) are both true → P0
   - Else if service failure (a) and deadline (d) are both true → P0
2. **Check for P1 conditions**:
   - If service failure (a) and business impact (b) are both true → P1
   - Else if urgent request (f) or no workaround (c) is true → P2
   - Else if deadline (d) or executive sender (e) is true → P1
   - Else if service failure (a) is true → P1
   - Else if business impact (b) is true → P1
3. **Default to P3** if none of the above conditions apply.

## Cautions
- Conditions must be evaluated in strict sequence; no condition can override a previously evaluated true condition.
- Default priority (P3) applies only when all conditions are false.
- Workaround availability and deadline timing must be explicitly checked from the email content.
- Urgent request (f) is only true if the sender explicitly asks for urgent or immediate action, not implied by context.
- Executive sender (e) is determined by the sender's role, not just their name.

Current observations and environment feedback always override this skill.