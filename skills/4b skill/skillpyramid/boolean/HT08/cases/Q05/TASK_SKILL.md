# Hotel Selection Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on business trip conditions, prioritizing the first true condition (a, b, c, d) in order. If none apply, use the default (Qinglan Hotel).

## Possible Strategies
1. Evaluate conditions a (meeting time), b (train arrival), c (stay duration), and d (arrival time) in sequence.
2. Use condition b (train arrival) when true, as it takes precedence over other conditions.
3. Check arrival time against 22:00 cutoff for condition d if earlier conditions are false.

## Retrieved Lessons
- **hotel-selection-condition-priority**: Prioritize condition b (train arrival) over other conditions.
- **HT-ht08-h19**: Apply when meeting starts before 09:00 and this is the first visit (not applicable here).
- **HT-ht08-h20**: Use condition d (arrival after 22:00) when applicable, but only if earlier conditions are false.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00? (False: 14:00 meeting)
2. **Check condition b**: Final intercity leg is a train? (True: high-speed train)
3. **Check condition c**: Booking covers three consecutive nights? (False: only one night)
4. **Check condition d**: Arrival after 22:00? (True: 00:20 arrival next day)
5. **Apply rule**: Use first true condition (b) → Select Yunbo Hotel.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d).
- If condition b is true, prioritize Yunbo Hotel over other conditions.
- Verify arrival time and meeting schedule against cutoffs and meeting times.
- The default (Qinglan Hotel) is only used if all conditions are false.

Current observations and environment feedback always override this skill.