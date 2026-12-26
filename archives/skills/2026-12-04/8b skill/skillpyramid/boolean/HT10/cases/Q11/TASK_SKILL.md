# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy conditions and the lead guest's itinerary details.

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 on the day after check-in (condition `a`).
2. Verify if the lead guest's intercity leg is a train (condition `b`).
3. Confirm if the booking covers at least three consecutive nights (condition `c`).
4. Use priority rules from condition-a logic to exclude certain hotels when applicable.

## Retrieved Lessons
- When condition `a` (meeting before 09:00) is true, apply priority rules (Yunbo > Qinglan > Songting) and exclude Hechuan Hotel.
- When condition `b` (train arrival) is true and evaluated first, select Songting Hotel.
- When conditions `e` (first visit) and `f` (≥2 people) are both true, select Qinglan Hotel.

## Execution Checklist
1. **Check condition `a`**: The meeting starts at 08:20, which is strictly before 09:00. **Condition `a` is true**.
2. **Check condition `b`**: The lead guest arrives by intercity train. **Condition `b` is true**, but since `a` is already true, this is not evaluated further.
3. **Check condition `c`**: The trip spans 5 consecutive nights, satisfying the three-night requirement. **Condition `c` is true**, but again, `a` takes precedence.
4. **Apply priority rules**: Since `a` is true, use the priority order: Yunbo Hotel (highest priority), followed by Qinglan Hotel, then Songting Hotel. Hechuan Hotel is excluded.

## Cautions
- Ensure accurate identification of meeting times and travel modes.
- Verify the number of consecutive nights to confirm condition `c`.
- The lead guest is traveling alone (f = false), so conditions involving group size (f) are not applicable.
- The default selection (if all conditions are false) would require additional policy guidelines not provided here.

Current observations and environment feedback always override this skill.