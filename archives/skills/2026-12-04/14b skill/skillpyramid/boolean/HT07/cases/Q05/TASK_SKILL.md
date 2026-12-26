# Hotel Selection for Business Trips

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel (Songting, Yunbo, Hechuan, or Qinglan) based on the company's travel policy, using structured conditions and defaults.

## Possible Strategies
Evaluate three pre-defined conditions in sequence using trip facts (arrival time, guest history, travel method, etc.). Map the first true condition to a hotel selection. If all conditions fail, use the default Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h05: Songting Hotel is selected when condition **a** (early meeting) is true. If **a** is false and **b**, **c** are false, fall back to Qinglan Hotel.
- HT-ht07-h15: Yunbo Hotel is selected when condition **c** (three-night stay) is true. If **c** is false and **a**, **b** are false, fall back to Qinglan Hotel.
- HT-ht07-h08: Qinglan Hotel is selected when **a**, **b**, **c** are all false.

## Execution Checklist
1. **Parse trip facts:**
   - **a**: Meeting starts strictly before 09:00 on the morning after check-in? (False: meeting at 14:00)
   - **b**: Final intercity leg is a train? (False: flight used)
   - **c**: Booking covers at least three consecutive nights? (False: one-night stay)
   - **d**: Arrival at or after 22:00 on check-in date? (False: arrival at 20:40)
   - **e**: Lead guest's first visit to the city? (False: prior visit)
   - **f**: At least two people on the trip? (True: 3 travelers)

2. **Evaluate conditions in order:**
   - Condition 1: **a** (early meeting) is false → skip.
   - Condition 2: **b** (train arrival) is false → skip.
   - Condition 3: **c** (three-night stay) is false → skip.

3. **Default selection:**
   - All conditions **a**, **b**, **c** are false → use Qinglan Hotel (default).

## Cautions
- Conditions must be evaluated in strict order. Earlier conditions override later ones.
- Default Qinglan Hotel is only used when **a**, **b**, **c** are all false.
- Travel method (flight vs train) directly affects **b** evaluation.
- Ensure **f** (group travel) is not mistakenly included in conditions unless explicitly required.

Current observations and environment feedback always override this skill.