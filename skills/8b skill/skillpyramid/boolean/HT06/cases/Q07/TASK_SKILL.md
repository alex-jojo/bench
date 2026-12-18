# Condition-Based Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a (early meeting), b (train arrival), and c (three+ nights) in order, or use the default rule when all conditions fail.

## Possible Strategies
1. **Check condition a**: The meeting starts at 08:45, which is strictly before 09:00 on the day after check-in. This makes condition **a = true**.
2. **Evaluate condition b**: The lead guest arrived via flight, so **b = false** (train arrival is required for b = true).
3. **Confirm condition c**: The trip covers 4 consecutive nights, satisfying **c = true**. However, since **a = true**, we prioritize condition a.
4. **Default rule (d)**: Arrival at 00:20 the day after check-in (after 22:00 cutoff) makes **d = true**, but this only applies if a, b, c are all false.

## Retrieved Lessons
- **Condition a** (meeting before 09:00) overrides other conditions. 
- **Condition b** (train arrival) maps to **Qinglan Hotel**, but this case uses a flight (b = false).
- **Condition c** (three+ nights) is satisfied but not prioritized due to a = true.
- **Default rule (d)** applies only if a, b, c are false, which is not the case here.

## Execution Checklist
1. **Check meeting time**: Confirm the first meeting is at 08:45 (a = true).
2. **Verify intercity leg**: Flight arrival (b = false).
3. **Confirm stay duration**: 4 consecutive nights (c = true).
4. **Check arrival time**: 00:20 on the day after check-in (d = true).
5. **Group size**: Only the lead guest (f = false).
6. **First visit**: Lead guest’s first visit to the city (e = true).

## Cautions
- **Avoid Songting Hotel** when **a = true** (as per HT-ht06-h12).
- **Avoid Qinglan Hotel** when **a = true** (as per HT-ht06-h01).
- **Condition a** takes precedence over **c** and **d**.
- **Default rule (d)** is not applicable here since **a = true**.

Current observations and environment feedback always override this skill.