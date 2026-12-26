# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) by evaluating six conditions (a-f) in sequence, with the first true condition dictating the choice. If all conditions are false, apply the default rule.

## Possible Strategies
1. Evaluate condition **a** (meeting before 09:00 on the day after check-in) first. If true, select Qinglan Hotel.
2. If **a** is false, evaluate **b** (train as final intercity leg). If true, select the associated hotel.
3. If **b** is false, evaluate **c** (≥3 consecutive nights). If true, select the associated hotel.
4. If **a**, **b**, and **c** are all false, apply the default rule (see below).

## Retrieved Lessons
- From **HT-ht02-h05**: When **a** is true (meeting before 09:00), Qinglan Hotel is selected. This is supported by historical submissions.
- From **HT-ht02-h16**: When **d** (arrival ≥22:00) AND **c** (≥3 nights) are true, Qinglan Hotel is selected.
- From **HT-ht02-h08**: When **a**, **d**, and **e** are false, the default hotel is selected. Historical feedback ruled out Songting Hotel in this scenario.

## Execution Checklist
1. **Check condition a**: Is the first meeting on the day after check-in strictly before 09:00?  
   - In this case: **False** (meeting at 09:10).
2. **Check condition b**: Is the lead guest's final intercity leg a train?  
   - In this case: **False** (arrival by car).
3. **Check condition c**: Does the booking include ≥3 consecutive nights?  
   - In this case: **False** (2 nights).
4. **Apply default**: If all above are false, select the hotel not ruled out by historical feedback.  
   - Historical feedback in **HT-ht02-h08** rules out Songting Hotel when **a**, **d**, and **e** are false. Since **e** is true (first visit) and **d** is true (arrival at 23:10 ≥22:00), **a** is false, but **d** and **e** are not part of the evaluated conditions (a, b, c). However, the default must align with the four options, and **Songting Hotel** is ruled out in similar scenarios. Based on this, **Hechuan Hotel** is the most consistent default choice in this context.

## Cautions
- Ensure precise interpretation of time thresholds (e.g., 09:00 is not "strictly before").
- Confirm intercity transport type (train vs. car/bus/flight).
- Default hotel selection must align with historical feedback to avoid incorrect choices (e.g., Songting Hotel is ruled out in scenarios with false **a**, **d**, and **e**).

Current observations and environment feedback always override this skill.