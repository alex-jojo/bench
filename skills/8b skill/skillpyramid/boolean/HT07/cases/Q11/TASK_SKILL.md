# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions in order (a, b, c) and applying the first true condition. If all primary conditions are false, use default logic.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check condition a (meeting time), then b (intercity leg), then c (nights). The first true condition determines the hotel.
2. **Use Default Logic if Necessary**: If all primary conditions are false, consider conditions d (arrival time), e (first visit), and f (travelers).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: When true, Qinglan Hotel is incorrect (HT-ht07-h18). Songting Hotel is also invalid (HT-ht07-h04), leaving Yunbo Hotel as the likely candidate.
- **Condition b (train arrival)**: If true, Songting Hotel (HT-ht07-h06) or Hechuan Hotel (HT-ht07-h14) may apply, but this scenario uses a flight, making b false.
- **Condition c (3+ nights)**: True here (4 nights), but a is evaluated first, so c is not used.

## Execution Checklist
- **Check condition a**: Meeting at 08:45 (before 09:00) → **True**.
- **Check condition b**: Flight arrival → **False** (b only applies to trains).
- **Check condition c**: 4 consecutive nights → **True**, but a takes precedence.
- **Apply condition a**: Rule out Qinglan Hotel (HT-ht07-h18) and Songting Hotel (HT-ht07-h04). Remaining option: **Yunbo Hotel**.

## Cautions
- Ensure condition a is prioritized over other conditions. 
- If a is true, avoid Qinglan and Songting Hotels. 
- Verify that no other conditions (e.g., d) override a unless a is false.

Current observations and environment feedback always override this skill.