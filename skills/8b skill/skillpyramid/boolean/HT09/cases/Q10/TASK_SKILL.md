# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on sequential condition evaluation (a → b → c) and company travel policies.

## Possible Strategies
1. Evaluate conditions in order: a (meeting time), b (arrival method), c (nights)
2. Use the first true condition to select the hotel
3. If all conditions are false, apply default logic

## Retrieved Lessons
- When condition `a` (meeting before 09:00) is true, select **Yunbo Hotel** (HT-ht09-h07)
- When condition `c` (3 consecutive nights) is true, select **Yunbo Hotel** (HT-ht09-h19)
- Use sequential evaluation with `a` > `b` > `c` (condition-to-hotel-selector)

## Execution Checklist
1. Check if meeting starts before 09:00 (a = true) → select Yunbo Hotel
2. If not, check if arrival is by train (b = true) → select Qinglan Hotel
3. If not, check if booking covers 3 nights (c = true) → select Yunbo Hotel
4. If all conditions false, check arrival ≥22:00 and group ≥2 (d and f) → select Songting Hotel
5. If none, use default hotel selection

## Cautions
- Always evaluate conditions in strict order: a → b → c
- Verify arrival time against 22:00 cutoff for condition d
- Ensure group size and visit status match condition e
- The lead guest's intercity coach arrival makes b = false

Current observations and environment feedback always override this skill.