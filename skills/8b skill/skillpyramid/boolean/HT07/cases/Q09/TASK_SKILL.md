# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions related to arrival time, transportation, and trip duration.

## Possible Strategies
Evaluate the three ordered conditions (a, b, c) in sequence. If none are met, use the default selection based on remaining factors like first visit and arrival timing.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Incorrectly associated with Qinglan Hotel (HT-ht07-h18). 
- **Condition b (train arrival)**: Linked to both Songting Hotel (HT-ht07-h06) and Hechuan Hotel (HT-ht07-h14), but this scenario involves a car arrival (b = false).
- **Condition c (three consecutive nights)**: Invalid here (trip is two nights, c = false).
- **Default selection**: Prioritize first-time visitors (e = true) and late arrivals (d = true) when conditions a, b, c are false.

## Execution Checklist
1. **Check condition a**: Meeting starts at 09:10 (false).
2. **Check condition b**: Arrival by car (false).
3. **Check condition c**: Two consecutive nights (false).
4. **Default selection**: Since all conditions are false, prioritize hotels for first-time visitors (e = true) and late arrivals (d = true). 
5. **Select hotel**: Hechuan Hotel (associated with train travel in HT-ht07-h14) or Qinglan Hotel (ruled out by HT-ht07-h18). Based on first-time visit and late arrival, **Hechuan Hotel** is the most likely default.

## Cautions
- Conditions a, b, c are evaluated in order. Default selection depends on unlisted factors like first visit (e) and arrival timing (d).
- Avoid selecting Qinglan Hotel when condition a is true (HT-ht07-h18).
- If multiple conditions apply, prioritize the first true condition in the order a → b → c.

Current observations and environment feedback always override this skill.