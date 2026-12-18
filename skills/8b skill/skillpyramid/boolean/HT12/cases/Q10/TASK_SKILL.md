# Hotel Selection by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. **Evaluate conditions in strict priority order (a → b → c)**:
   - **Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in. The first meeting starts at 08:20, so **a is true**.
   - **Condition b**: Confirm the lead guest's intercity leg is a train (true for train, false for coach, flight, or car). The lead guest arrives by intercity train, so **b is true** (but evaluated after a).
   - **Condition c**: Verify the booking covers at least three consecutive nights. The trip is for 2 nights, so **c is false**.
2. **Select hotel based on first true condition**:
   - Since **a is true**, the hotel mapped to condition **a** is selected. Based on the framework, this corresponds to **Songting Hotel** (as per retrieved skill examples, though feedback could override).
3. **Default fallback**: If all conditions (a-c) were false, **Qinglan Hotel** would be selected.

## Retrieved Lessons
- **Condition a (meeting time)** takes priority and is true here, mapping to **Songting Hotel**.
- **Condition b (train arrival)** is true but secondary to a.
- **Condition c (3+ nights)** is false, so no impact.
- **Default (Qinglan Hotel)** is only used if all conditions fail.

## Execution Checklist
- **Confirm meeting time** (08:20) is strictly before 09:00 → **a is true**.
- **Verify intercity transport** (train) → **b is true** (but a overrides).
- **Check stay duration** (2 nights) → **c is false**.
- **Select hotel for first true condition (a)** → **Songting Hotel**.

## Cautions
- Ensure conditions are evaluated in **strict priority order (a → b → c)**.
- **Feedback may rule out mappings** (e.g., Songting Hotel for a in some cases).
- **No condition overrides earlier conditions** in the sequence.
- **Default (Qinglan Hotel)** applies only if all conditions (a-c) are false.

Current observations and environment feedback always override this skill.