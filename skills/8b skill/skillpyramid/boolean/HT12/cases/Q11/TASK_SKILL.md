# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. **Check condition a**: Determine if the first meeting after check-in starts strictly before 09:00 (08:59 is true, 09:00 and 09:10 are false).
2. **Check condition b**: Verify if the lead guest's intercity leg is a train (true for train, false for flight, coach, or car).
3. **Check condition c**: Confirm if the booking covers at least three consecutive nights.
4. **Apply default**: If all conditions (a-c) are false, select Qinglan Hotel.

## Retrieved Lessons
- Use a → b → c condition ordering with Qinglan Hotel as default.
- Conditions must be evaluated in fixed priority order (a → b → c).
- No condition overrides earlier conditions in the sequence.
- Default selection (Qinglan Hotel) is only used when all primary conditions (a-c) are false.

## Execution Checklist
- **Condition a check**: The first meeting starts at 09:30, which is after 09:00 → **false**.
- **Condition b check**: The lead guest arrived via flight (b=false) → **false**.
- **Condition c check**: The stay is for one night (c=false) → **false**.
- **Default application**: All conditions (a-c) are false → **Select Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in exact order (a → b → c).
- Flight arrivals (b=false) and single-night stays (c=false) may trigger default fallback.
- Verify arrival time (d) against 22:00 cutoff only if conditions a-c are relevant.
- Current observations and environment feedback always override this skill.