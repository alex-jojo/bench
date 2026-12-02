# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate trip conditions (a, b, c, d) in order of priority and delegate to the train-arrival-late-check-in skill when conditions b and d are both true. The goal is to select the correct hotel based on the company's travel policy.

## Possible Strategies
1. Check condition a (meeting time) first. If true, select Yunbo Hotel.
2. If a is false, check conditions b (train arrival) and d (arrival after 22:00). If both true, select Yunbo Hotel.
3. If b/d are false, check condition c (three consecutive nights). If true, select Hechuan Hotel.
4. If c is false, check condition d (arrival after 22:00). If true, select Yunbo Hotel.
5. If none are true, use the default hotel selection logic.

## Retrieved Lessons
- HT-ht11-h09: When condition a (meeting before 09:00) is true, select Yunbo Hotel.
- HT-ht11-h07: When conditions b (train arrival) and d (arrival after 22:00) are both true, select Yunbo Hotel.
- HT-ht11-h10: When condition c (three consecutive nights) is true, select Hechuan Hotel.
- hotel-selection-based-on-condition-priority: Evaluate conditions in priority order (a → b → c → d) and delegate to specialized skills when applicable.

## Execution Checklist
- **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in. The meeting is at 08:45, so condition a is true.
- **If a is true**: Select Yunbo Hotel.
- **If a is false**: Check conditions b and d. The lead guest arrives by flight (not train), so condition b is false. Arrival is at 20:40 (before 22:00), so condition d is false.
- **If b/d are false**: Check condition c. The trip covers one night, so condition c is false.
- **If c is false**: Check condition d. Arrival is before 22:00, so condition d is false.
- **If none are true**: Use the default hotel selection logic.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d). Prioritize condition a over others unless overridden by later conditions.
- The lead guest's arrival method (flight) and arrival time (20:40) affect conditions b and d.
- The trip duration (one night) affects condition c.
- The lead guest's prior visit to the city (condition e is false) and single traveler status (condition f is false) do not influence the priority conditions but may affect other policies.