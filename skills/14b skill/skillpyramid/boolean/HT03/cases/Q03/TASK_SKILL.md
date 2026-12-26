# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy evaluation rules, which involve conditions a-f and a default mapping.

## Possible Strategies
Evaluate conditions a-f in strict sequence (a → b → c → d → e → f), selecting the first true condition's associated hotel. If all conditions are false, apply the default hotel. The conditions are constructed from distinct facts, with each of the six facts (a-f) used exactly once across the three conditions.

## Retrieved Lessons
- HT-ht03-h20: Train travel (b) triggers Yunbo Hotel when combined with three-night stay (c) and late arrival (d)
- HT-ht03-h12: Three-night stay (c) AND late arrival (d) maps to Hechuan Hotel
- HT-ht03-h10: First visit (e) AND late arrival (d) maps to Songting Hotel

## Execution Checklist
1. **Evaluate condition a**: Check if the first meeting starts strictly before 09:00 on the morning after check-in. If true, select the hotel mapped to condition a.
2. **If a is false, evaluate condition b**: Check if the lead guest's final intercity leg is a train (train = true). If true, select the hotel mapped to condition b.
3. **If b is false, evaluate condition c**: Check if the booking covers at least three consecutive nights. If true, select the hotel mapped to condition c.
4. **If c is false, evaluate condition d**: Compare arrival time with 22:00 on check-in date. If arrival is at or after 22:00, select the hotel mapped to condition d.
5. **If d is false, evaluate condition e**: Check if this is the lead guest's first visit to the city. If true, select the hotel mapped to condition e.
6. **If e is false, evaluate condition f**: Check if at least two people are on the trip. If true, select the hotel mapped to condition f.
7. **If all conditions are false, apply the default hotel**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f). No deviation is allowed.
- Each of the six facts (a-f) must be used exactly once across the three conditions.
- The default hotel is only used when all conditions are explicitly false.
- Hotel mappings are determined by the first true condition in the evaluation sequence.

Current observations and environment feedback always override this skill.