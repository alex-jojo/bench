# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip itinerary by evaluating conditions in strict order: a → b → c → d → e → f, selecting the first true condition's mapped hotel.

## Possible Strategies
1. Use core condition evaluation logic to determine the first true condition in sequence
2. Map the first true condition to the appropriate hotel based on predefined rules
3. Apply exclusion logic when specific condition combinations are met

## Retrieved Lessons
- HT-ht02-h17: Selects Yunbo Hotel when condition d (arrival at or after 22:00) is the first true condition
- HT-ht02-h19: Selects Qinglan Hotel when conditions d and c are both true
- HT-ht02-h03: Selects hotel based on three-night stay (c) with early arrival (NOT d)
- HT-ht02-h04: Excludes Qinglan Hotel when condition a is true and e is false
- core-condition-evaluation-logic: Evaluates conditions in strict order a→b→c→d→e→f

## Execution Checklist
1. Evaluate condition a: Check if meeting starts before 09:00 on the morning after check-in
   - If true, select hotel mapped to condition a
   - If false, proceed to condition b
2. Evaluate condition b: Check if lead guest's final intercity leg is a train
   - If true, select hotel mapped to condition b
   - If false, proceed to condition c
3. Evaluate condition c: Check if booking covers at least three consecutive nights
   - If true, select hotel mapped to condition c
   - If false, proceed to condition d
4. Evaluate condition d: Check if arrival is at or after 22:00 on check-in date
   - If true, select hotel mapped to condition d
   - If false, proceed to condition e
5. Evaluate condition e: Check if this is the lead guest's first visit to the city
   - If true, select hotel mapped to condition e
   - If false, proceed to condition f
6. Evaluate condition f: Check if at least two people are on the trip
   - If true, select hotel mapped to condition f
   - If all conditions are false, use default hotel selection

## Cautions
- Must follow the strict evaluation order a→b→c→d→e→f
- Each of the six facts (a-f) must be used exactly once across conditions
- Hotel mappings for conditions must be explicitly defined in higher-level rules
- When multiple conditions are true, only the first one in the evaluation sequence determines the hotel
- Exclusion logic (like HT-ht02-h04) must be applied before final hotel selection

Current observations and environment feedback always override this skill.