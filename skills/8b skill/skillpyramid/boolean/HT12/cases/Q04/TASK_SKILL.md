# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. **Evaluate conditions in strict priority order**: 
   - **Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in (08:59 is true, 09:00 and 09:10 are false).
   - **Condition b**: Verify if the lead guest's intercity leg is a train (true for train, false for coach, flight, or car).
   - **Condition c**: Confirm if the booking covers at least three consecutive nights.
2. **Select hotel associated with the first true condition**:
   - If **a** is true → Select hotel mapped to **a** (e.g., Songting Hotel).
   - If **b** is true → Select hotel mapped to **b** (e.g., Yunbo Hotel).
   - If **c** is true → Select hotel mapped to **c** (e.g., Hechuan Hotel).
3. **If all conditions (a-c) are false**, apply **default selection (Qinglan Hotel)**.

## Retrieved Lessons
- **condition-priority-hotel-assignment**: Prioritize conditions a → b → c with Qinglan Hotel as default. Condition a (meeting before 09:00) maps to Songting Hotel, condition b (train arrival) maps to Yunbo Hotel, and condition c (three nights) maps to Hechuan Hotel. Default fallback is Qinglan Hotel.

## Execution Checklist
- **Check condition a**: Meeting starts at 08:59 → **True**.
- **Check condition b**: Arrival by intercity coach → **False**.
- **Check condition c**: Booking for 3 consecutive nights → **True**.
- **Select hotel**: First true condition is **a** → **Songting Hotel**.

## Cautions
- Ensure conditions are evaluated in fixed priority order (a → b → c).
- No condition overrides earlier conditions in the sequence.
- Default selection (Qinglan Hotel) is only used when all primary conditions (a-c) are false.
- Hotel-specific mappings are defined in implementing skills, but conflicting mappings are resolved via priority order and feedback.

Current observations and environment feedback always override this skill.