# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel for a business trip based on the company's travel policy, considering factors like arrival time, meeting schedule, transportation type, and stay duration.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting time), then b (transport type), then c (stay duration). Use the first true condition.
2. **Apply Hotel Rules**: 
   - If condition a is true (meeting before 09:00 on the day after check-in), use the lead guest's first visit status (e) and transport type (b).
   - If condition b is true (train arrival), select the hotel based on the lead guest's first visit and arrival time.
   - If condition c is true (3+ nights), use the hotel based on arrival time and first visit status.

## Retrieved Lessons
- **HT-ht05-h13**: When the lead guest arrives by train (b true), stays 3 nights (c true), and is visiting for the first time (e true), Qinglan Hotel is selected if arrival is after 22:00 (d true). However, if arrival is before 22:00 (d false), this rule does not apply.
- **HT-ht05-h12**: A high-speed train (b true) leads to Yunbo Hotel.
- **HT-ht05-h09**: If condition a is true (meeting before 09:00), the hotel is not Qinglan.

## Execution Checklist
1. **Check Condition a**: 
   - Meeting starts strictly before 09:00 on the day after check-in.
   - If true, evaluate e (first visit) and b (transport type).
2. **Check Condition b** (if a is false):
   - Final intercity leg is a train (b true).
   - If true, evaluate e (first visit) and d (arrival time).
3. **Check Condition c** (if a and b are false):
   - Stay covers at least 3 consecutive nights.
   - If true, evaluate e (first visit) and d (arrival time).
4. **Default**: If none of the conditions are true, select the hotel based on the default policy.

## Cautions
- **Condition Order**: Always evaluate conditions in the order a → b → c. The first true condition determines the hotel.
- **Arrival Time**: If arrival is before 22:00 (d false), condition d is not satisfied.
- **First Visit**: If the lead guest is visiting for the first time (e true), this affects the hotel selection.
- **Transport Type**: A train (b true) triggers specific hotel rules, while other transport types (bus, flight, car) do not.
- **Feedback Override**: Current environment feedback always overrides the generated skill.