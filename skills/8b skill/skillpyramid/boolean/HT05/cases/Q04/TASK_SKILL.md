# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a-f in sequence based on the trip itinerary and company policy.

## Possible Strategies
Evaluate conditions a-f in order of priority (a → b → c → d → e → f). The first true condition determines the hotel selection. If all conditions are false, use the default option.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Selects **Hechuan Hotel** when true (ht-ht05-h11).
- **Condition b (train arrival)**: Selects **Yunbo Hotel** when true (ht-ht05-h12, HT-ht05-h16).
- **Condition c (3 consecutive nights)**: Not explicitly mapped but evaluated in sequence.
- **Condition d (arrival after 22:00)**: Selects **Yunbo Hotel** when true (ht-ht05-h07).
- **Condition e (first visit)**: Not explicitly mapped but evaluated in sequence.
- **Condition f (at least two people)**: Selects **Qinglan Hotel** when true (ht-ht05-h13).

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:59 (before 09:00) → **True**. Select **Hechuan Hotel**.
2. **Check condition b**: Arrival by intercity coach (not train) → **False**.
3. **Check condition c**: 3 consecutive nights → **True** (but a is already true).
4. **Check condition d**: Arrival at 21:59 (before 22:00) → **False**.
5. **Check condition e**: Lead guest has visited before → **False**.
6. **Check condition f**: 2 travelers → **True** (but a is already true).

## Cautions
- **Condition a takes precedence** over other conditions (including c and f) due to evaluation order.
- **Arrival time (21:59)** is before 22:00, so condition d is false.
- **Train arrival (b)** is false, so Yunbo Hotel is not selected via this path.
- **Default hotel (Qinglan Hotel)** is only used if all conditions are false.

Current observations and environment feedback always override this skill.