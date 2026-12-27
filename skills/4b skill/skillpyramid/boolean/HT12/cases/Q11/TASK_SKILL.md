# HotelSelectorBasedOnConditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Condition-based hotel selection for business trips, evaluating six facts in strict order with overrides.

## Possible Strategies
1. Evaluate conditions a (meeting time), b (train arrival), c (stay duration), d (arrival time), e (first visit), f (trip size) in sequence.
2. Prioritize condition d (arrival after 22:00) overriding a (meeting before 09:00) when both are true.
3. Use e (first visit) as a fallback if other conditions fail.

## Retrieved Lessons
- **HechuanHotelSelector**: d overrides a when both are true; e selects Hechuan Hotel.
- **HotelSelectionWithConditionPriority**: strict evaluation order with overrides.
- **HT-ht12-h01**: a (meeting before 09:00) selects Songting Hotel, but overridden by d or e.

## Execution Checklist
1. Check if a is true (meeting before 09:00): **False** (meeting at 09:30).
2. Check if b is true (train arrival): **False** (flight arrival).
3. Check if c is true (three nights): **False** (one night stay).
4. Check if d is true (arrival after 22:00): **False** (arrival at 19:30).
5. Check if e is true (first visit): **True** (lead guest's first time).
6. Check if f is true (multiple travelers): **False** (only lead guest).

## Cautions
- Always follow condition evaluation order: a → b → c → d → e → f.
- Ensure all six facts are applied exactly once.
- If e is true, Hechuan Hotel is selected regardless of other conditions.
- Current observations override all rules.