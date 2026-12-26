# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a-f in sequence and applying company travel policies to business trip itineraries.

## Possible Strategies
1. Evaluate conditions in order: a (meeting time), b (arrival transport), c (booking duration), d (arrival time), e (first visit), f (group size).
2. Use the first true condition to determine the hotel selection.
3. If all conditions are false, use the default option.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Select Qinglan Hotel if this is the first true condition (HT-ht06-h20).
- **Condition c (three consecutive nights)**: Select Hechuan Hotel if this is the first true condition (HT-ht06-h14).
- **Condition b (train arrival)**: Select Yunbo Hotel or Qinglan Hotel if this is the first true condition (HT-ht06-h11, HT-ht06-h10).
- **Condition d (arrival after 22:00)**: Select Qinglan Hotel if this is the first true condition (HT-ht06-h20).

## Execution Checklist
1. **Identify conditions**: 
   - **Condition a**: First meeting starts at 08:59 → **True**.
   - **Condition b**: Arriving by coach → **False**.
   - **Condition c**: Booking covers 3 nights → **True**.
   - **Condition d**: Arrival at 21:59 → **False**.
   - **Condition e**: First visit → **True**.
   - **Condition f**: 2 travelers → **True**.
2. **Evaluate in order**:
   - **Condition a** is the first true condition.
3. **Select hotel**:
   - Based on HT-ht06-h20, **Qinglan Hotel** is selected when condition a is the first true condition.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Ensure accurate parsing of arrival times and transport types.
- If multiple conditions are true, the first evaluated condition takes precedence.
- The default option is only used if all conditions are false.

Current observations and environment feedback always override this skill.