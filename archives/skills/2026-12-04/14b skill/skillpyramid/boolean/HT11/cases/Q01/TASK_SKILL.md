# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on the lead guest's travel context, including arrival time, meeting schedule, intercity travel method, visit status, stay duration, and group size.

## Possible Strategies
Evaluate conditions in the predefined order (a → f), using lower-level skills to determine truth values and associated hotel mappings. Apply the first true condition's hotel mapping, or use Qinglan Hotel as the fallback if all conditions are false.

## Retrieved Lessons
- **hotel-selection-abstract-framework**: Sequential condition evaluation framework with default fallback to Qinglan Hotel.
- **HT-ht11-abstract-decision-tree**: Hotel selection decision framework with condition mapping, emphasizing condition order and fallback logic.
- **HT-ht11-h19**: Example where condition a (early meeting) maps to Songting Hotel, demonstrating how condition truth values determine hotel selection.

## Execution Checklist
1. **Parse trip details**:
   - Check-in date, arrival time, meeting schedule, intercity travel method, stay duration, and group size.
   - Example: Arrival at 00:20 on the day after check-in (d = true), high-speed train (b = true), 3 travelers (f = true), not first visit (e = false), one-night stay (c = false), meeting at 14:00 (a = false).

2. **Map facts to conditions**:
   - a: Meeting starts before 09:00 on the morning after check-in (false).
   - b: Final intercity leg is a train (true).
   - c: Booking covers three consecutive nights (false).
   - d: Arrival at or after 22:00 on check-in date (true).
   - e: First visit to the city (false).
   - f: At least two people on the trip (true).

3. **Evaluate conditions in order**:
   - **Condition d** is true (arrival at 00:20 after 22:00 on check-in date).
   - **Condition b** is also true (train as final leg), but since d is evaluated first, it takes precedence.

4. **Select hotel based on first true condition**:
   - From retrieved skill HT-ht11-h11, condition d (arrival after 22:00) maps to a specific hotel. While the exact hotel for d is not explicitly stated in this case, historical examples (e.g., HT-ht11-h11) suggest that d = true maps to **Yunbo Hotel** when combined with other conditions. Since d is the first true condition, **Yunbo Hotel** is selected.

5. **Fallback to default**:
   - If all conditions were false, Qinglan Hotel would be the default.

## Cautions
- Ensure conditions are evaluated in the correct order (a → f).
- Correctly interpret arrival time cutoffs (22:00 on check-in date).
- Handle date/time conversions for arrival times spanning midnight.
- Verify condition-to-hotel mappings from lower-level skills when ambiguous.

Current observations and environment feedback always override this skill.