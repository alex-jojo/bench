# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a-f) when the lead guest's final intercity leg is a train, meeting starts before 09:00, and arrival time meets the cutoff.

## Possible Strategies
1. Check condition a (meeting before 09:00 on check-in day +1) first. If true, select Songting Hotel.
2. If a is false, check condition b (train arrival). If true, select Hechuan Hotel.
3. If b is false, check condition c (≥3 nights). If true, select Hechuan Hotel.
4. If c is false, check condition d (arrival ≥22:00). If true, select Qinglan Hotel.
5. If d is false, check condition e (first visit). If true, select Yunbo Hotel.
6. If all conditions false, use default hotel (Qinglan Hotel).

## Retrieved Lessons
- **evaluate-first-true-condition-for-hotel**: Sequentially check conditions a-f in priority order.
- **HT-ht09-h11**: Select Songting Hotel if condition a (early meeting) is true.
- **HT-ht09-h09**: Select Hechuan Hotel if condition b (train arrival) is true.

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:20 (before 09:00) → **True**. Select Songting Hotel.
2. **Verify arrival time**: 23:10 on check-in date meets condition d (≥22:00) → **True**, but condition a takes precedence.
3. **Check group size**: Lead guest is alone → condition f is **False**.
4. **Check first visit**: Lead guest is visiting for the first time → condition e is **True**, but condition a is already true.

## Cautions
- Ensure arrival time meets condition d (≥22:00) if conditions a-f are false.
- Verify group size (f) and first-visit status (e) if conditions a-f are false.
- If condition a is true, prioritize it over other conditions.
- Always use the default hotel (Qinglan Hotel) if no conditions are true.