# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on business trip conditions, including meeting time, transportation method, stay duration, and arrival time.

## Possible Strategies
1. Evaluate conditions in order: a (meeting before 09:00), b (train arrival), c (three consecutive nights), d (arrival after 22:00).
2. Use the first true condition to select the hotel. If none are true, use the default (Qinglan Hotel).

## Retrieved Lessons
- **hotel-selection-condition-priority**: Prioritize condition b (train arrival) over others, but in this case, arrival is by coach (b is false).
- **HT-ht08-h19**: Select Hechuan Hotel if condition a is true, Yunbo Hotel if b is true, Songting Hotel if c is true, and Qinglan Hotel if d is true.
- **HT-ht08-h20**: Prioritize condition d (arrival after 22:00) when applicable, but condition c (three nights) is true and evaluated earlier.

## Execution Checklist
1. **Check condition a**: Meeting starts at 09:00 (not before 09:00) → **false**.
2. **Check condition b**: Arrival by coach (not train) → **false**.
3. **Check condition c**: Booking covers 3 consecutive nights → **true**. Select **Songting Hotel**.
4. **Check condition d**: Arrival at 22:00 (after 22:00) → **true**, but condition c is evaluated first and takes precedence.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d). If multiple conditions are true, the first one in order determines the hotel.
- Ensure the default (Qinglan Hotel) is used only when all conditions are false.
- The lead guest's first visit status (condition e) and trip size (condition f) are not directly used here but influence other conditions indirectly.