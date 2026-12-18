# Hotel Selection Based on Condition Evaluation Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a (early meeting), b (train arrival), and c (three consecutive nights) in priority order, mapping the first true condition to a specific hotel.

## Possible Strategies
1. Evaluate conditions in order: a → b → c → default
2. Map true conditions to hotels using established rules:
   - Condition a (meeting before 09:00) → Qinglan Hotel
   - Condition b (train arrival) → Hechuan Hotel
   - Condition c (three consecutive nights) → Hechuan Hotel
   - Default → Yunbo Hotel (fallback)

## Retrieved Lessons
- When condition a is true and prioritized, Qinglan Hotel is selected (ht-ht02-h16)
- Train arrival (condition b) maps to Hechuan Hotel when prioritized (HT-ht02-h14)
- Three consecutive nights (condition c) also map to Hechuan Hotel (HT-ht02-h03)
- Default selection uses fallback logic (hotel-selection-based-on-condition-evaluation)

## Execution Checklist
1. **Verify condition a**: Check if meeting starts strictly before 09:00 on check-in day
   - In this case: Meeting starts at 09:00 → **False**
2. **Check condition b**: Confirm lead guest arrived via train
   - In this case: Arrived by intercity coach → **False**
3. **Confirm condition c**: Verify booking covers 3 consecutive nights
   - In this case: Booking is for 3 consecutive nights → **True**
4. **Apply condition mapping**: Select Hechuan Hotel for condition c being first true
5. **Validate arrival time**: Compare arrival (22:00) to cutoff (22:00) → **True** (d = true)

## Cautions
- Ensure strict order of condition evaluation (a → b → c → default)
- Verify transportation type classifications (coach = false for condition b)
- Confirm meeting time cutoffs (09:00 = false for condition a)
- Use Yunbo Hotel only when all conditions fail

Current observations and environment feedback always override this skill.