# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel from four options (Songting, Yunbo, Hechuan, Qinglan) based on a business trip itinerary by sequentially evaluating conditions in a strict order (a → b → c → d → e → f) and applying the first true condition, with a default fallback when all conditions are false.

## Possible Strategies
Evaluate conditions in the specified order (a → b → c → d → e → f), using the first true condition to select the corresponding hotel. If all conditions are false, apply the default hotel.

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema**: High-level procedural schema for condition evaluation, emphasizing strict order and fallback.
- **hotel-selection-ordered-condition-evaluation**: Abstract pattern for sequential evaluation, ensuring conditions are checked in the correct sequence.
- **hotel-selection-condition-order**: Pattern for evaluating conditions in sequence, with explicit guardrails against reordering.

## Execution Checklist
1. **Parse trip details** to identify applicable facts:
   - a: Meeting starts strictly before 09:00 on the morning after check-in (true: 08:30).
   - b: Final intercity leg is a train (true: high-speed train).
   - c: Booking covers at least three consecutive nights (false: one night).
   - d: Arrival at or after 22:00 on check-in date (false: 19:30).
   - e: Lead guest’s first visit to the city (true).
   - f: At least two people on the trip (true: 2 travelers).

2. **Evaluate conditions in strict order**:
   - **Condition a**: True (meeting at 08:30). Select the hotel associated with condition **a**.
   - If **a** were false, evaluate **Condition b** (train travel, true). If **b** were false, evaluate **Condition c** (false), then **d** (false), then **e** (true), then **f** (true).

3. **Map the first true condition** to its corresponding hotel. Based on historical feedback (e.g., HT-ht03-h06), **a** likely maps to **Songting Hotel** or **Yunbo Hotel** (excluding **Hechuan Hotel** in this case).

4. **Apply the default hotel** if all conditions are false (not applicable here, as **a** is true).

## Cautions
- **Strict order is mandatory**: Conditions must be evaluated in the sequence a → b → c → d → e → f.
- **Default hotel is a fallback**: Only used when all conditions are false.
- **Arrival time comparisons**: Always use local time as specified in the task.
- **Historical feedback**: Avoid assumptions based on incorrect submissions (e.g., **Hechuan Hotel** was incorrect when **a** was true in HT-ht03-h06).

Current observations and environment feedback always override this skill.