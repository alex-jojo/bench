# Evaluate Conditions for Hotel Selection (evaluate-conditions-select-hotel)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel based on the lead guest's travel itinerary and company policy rules

## Possible Strategies
Evaluate three ordered conditions derived from travel facts (e.g., first visit, train arrival, check-in time) and select corresponding hotel, defaulting to Qinglan if no conditions match

## Retrieved Lessons
- HT-ht09-h19: Select Yunbo Hotel if lead guest's first visit (e) is true
- HT-ht09-h09: Select Hechuan Hotel when lead guest arrives by train and checks in at or after 22:00
- HT-ht09-h03: Evaluate conditions combining first visit, train arrival, and meeting time

## Execution Checklist
1. Check if condition a is true: Meeting starts before 09:00 on the morning after check-in date
   - False in this case (meeting at 09:10)
2. Check if condition b AND d is true: 
   - b = lead guest arrives by train (true)
   - d = arrival at or after 22:00 on check-in date (true at 23:10)
   - If true, select Hechuan Hotel
3. If no conditions match, check if condition e is true (first visit) and select Yunbo Hotel
4. If none apply, default to Qinglan Hotel

## Cautions
- Ensure conditions are evaluated in strict order
- Verify arrival time is in local destination time
- Confirm meeting time is on the morning after check-in

Current observations and environment feedback always override this skill.