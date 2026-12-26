# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for business trips by evaluating conditions in a strict sequence (a → b → c → d → e → f) and mapping the first true condition to a hotel option.

## Possible Strategies
Evaluate conditions in order:
1. Check if the first meeting starts strictly before 09:00 (a)
2. Verify if the lead guest's final intercity leg is a train (b)
3. Confirm if the booking covers at least three consecutive nights (c)
4. Assess if the hotel arrival is at or after 22:00 (d)
5. Check if it's the lead guest's first visit (e)
6. Validate if at least two people are traveling (f)

## Retrieved Lessons
- HT-ht12-h13: Train arrivals after 22:00 with first-time visitors require evaluating condition b (train) and d (late arrival) in sequence.
- HT-ht12-h14: 3-night stays with late arrival and first visit prioritize condition c (3-night stay) when true.
- ht-evaluate-conditions-in-order: Conditions must be evaluated in strict sequence (a → b → c → d → e → f), with the first true condition determining the hotel.

## Execution Checklist
1. Confirm the lead guest's final intercity leg is a train (b = true) → conventional passenger train matches this.
2. Validate hotel arrival is at or after 22:00 (d = true) → arrival expected at 22:00 confirms this.
3. Check if the lead guest is visiting for the first time (e = true) → yes.
4. Ensure at least two travelers (f = true) → 2 travelers confirmed.
5. Since a = false (meeting at 09:00), proceed to evaluate condition b (train arrival) next.
6. Condition b is true (train), so select the hotel mapped to condition b (Yunbo Hotel).

## Cautions
- Conditions must be evaluated in strict order; skipping or reordering may lead to incorrect hotel selection.
- The arrival time cutoff for condition d is precise (22:00).
- The type of transportation (train vs. flight) affects condition b evaluation.
- The default hotel (Qinglan) is only used when all conditions are false.

Current observations and environment feedback always override this skill.