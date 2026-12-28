# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel mode, arrival time, and meeting schedule according to the company's policy.

## Possible Strategies
Evaluate conditions in order (a → b → c → d). The first true condition determines the hotel selection. If all are false, use the default. Prioritize train arrival rules over other conditions.

## Retrieved Lessons
- HT-ht03-h10: Train arrival + late arrival (d) → Songting Hotel
- HT-ht03-h16: Early meeting (a) → delegates to train rule
- train-arrival-hotel-selection: Train arrival → Songting Hotel
- HT-ht03-h17: First true condition delegation
- HT-ht03-h07: Train or meeting → Songting Hotel

## Execution Checklist
1. Check condition a (meeting before 09:00): False (meeting starts at 09:00)
2. Check condition b (train arrival): True (conventional passenger train)
3. Check condition c (3 nights): True
4. Check condition d (arrival at 22:00): True
5. Since condition b is true and is the first true condition, apply train arrival rule
6. Confirm arrival time (22:00) meets d's requirement
7. Select Songting Hotel as per HT-ht03-h10 and train-arrival-hotel-selection

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d)
- Confirm arrival time and meeting time match local time
- Prioritize train arrival rules over other conditions
- Current observations and environment feedback always override this skill