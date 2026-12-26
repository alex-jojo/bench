# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on a predefined evaluation of six conditions (a-f) in a specific order

## Possible Strategies
Evaluate conditions in the order: a (early meeting) → b & d (train arrival after 22:00) → e (first visit). Select the hotel mapped to the first true condition, defaulting to the remaining option if all conditions are false.

## Retrieved Lessons
- HT-ht09-h07: When condition a (early meeting) is true, select Yunbo Hotel
- HT-ht09-h09: When conditions b (train arrival) and d (arrival after 22:00) are true, select Hechuan Hotel
- HT-ht09-h19: When condition e (first visit) is true, select Yunbo Hotel

## Execution Checklist
1. Parse the itinerary for:
   - Meeting time on day after check-in (condition a)
   - Arrival mode and time (conditions b and d)
   - First visit status (condition e)
   - Number of travelers (condition f)

2. Evaluate conditions in this strict order:
   - Condition a: Is the meeting before 09:00?
     - If true → Select Yunbo Hotel
   - Condition b & d: Is arrival by train and after 22:00?
     - If true → Select Hechuan Hotel
   - Condition e: Is this the guest's first visit?
     - If true → Select Yunbo Hotel

3. If all conditions are false, select the default hotel (Qinglan Hotel)

## Cautions
- Must follow strict evaluation order: a → b & d → e
- Verify arrival time is local to the destination city
- Confirm all six facts (a-f) are used exactly once across conditions
- The lead guest traveling alone makes condition f false

Current observations and environment feedback always override this skill.