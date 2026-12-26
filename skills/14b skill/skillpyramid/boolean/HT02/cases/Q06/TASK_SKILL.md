# Hotel Selection for Business Trip

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip itinerary by evaluating conditions a→b→c→d→e→f in strict order, using the first true condition to select the hotel.

## Possible Strategies
1. Evaluate conditions in the order a→b→c→d→e→f using the core condition evaluation logic.
2. Map the first true condition to the corresponding hotel based on predefined mappings (e.g., d→Yunbo Hotel, c→Qinglan Hotel).
3. If no conditions are true, use the default hotel.

## Retrieved Lessons
- **core-condition-evaluation-logic**: Conditions must be evaluated in the strict sequence a→b→c→d→e→f. The first true condition determines the hotel.
- **ht-ht02-h17**: Yunbo Hotel is selected when condition d (arrival at or after 22:00) is the first true condition.
- **HT-ht02-h19**: Qinglan Hotel is selected when conditions c (three consecutive nights) and d are true, with c taking precedence in the evaluation sequence.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in. If true, select the hotel mapped to condition a (not explicitly defined in retrieved skills, but likely Songting Hotel based on default logic).
2. **If a is false**, check condition b: Lead guest arrives via intercity train. If true, select the hotel mapped to condition b (not explicitly defined, but likely Hechuan Hotel as a fallback).
3. **If b is false**, check condition c: Booking covers three consecutive nights. In this case, c is false (2 nights), so proceed.
4. **Check condition d**: Arrival at or after 22:00 on check-in date. True (23:10), so select Yunbo Hotel if no higher-priority condition is true.
5. **If d is false**, check condition e: First visit to the city. False (visited before), so proceed.
6. **Check condition f**: At least two people on the trip. True, but this is the default condition and only applies if all others are false.

## Cautions
- Ensure conditions are evaluated in the strict order a→b→c→d→e→f.
- Avoid assuming hotel mappings for conditions not explicitly defined in retrieved skills (e.g., condition a).
- If condition a is true, the hotel mapping for a must be explicitly defined in higher-level rules, as the retrieved skills do not provide this information.

Current observations and environment feedback always override this skill.