# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel (Songting, Yunbo, Hechuan, Qinglan) based on company policy conditions (a-f) and trip details.

## Possible Strategies
Evaluate conditions a-f in sequence:
1. Check if condition **a** (early meeting) is true. If yes, select Qinglan Hotel (as per HT-ht02-h05).
2. If **a** is false, check **b** (train arrival). If true, ensure **c** (3+ nights) is also true (HT-ht02-h11).
3. If **b** and **c** are true, avoid Songting Hotel (HT-ht02-h11).
4. If **d** (arrival ≥22:00) is true, consider its priority relative to other conditions.
5. If **e** (first visit) is true, it may influence selection (HT-ht02-h12).
6. Default to fallback hotel if all conditions are false.

## Retrieved Lessons
- **hotel-selection-condition-evaluation**: Conditions a-f must be evaluated in strict order, with the first true condition determining the hotel choice.
- **HT-ht02-h11**: When **b** (train) and **c** (3+ nights) are true, avoid Songting Hotel.
- **HT-ht02-h05**: If **a** (meeting before 09:00) is true, Qinglan Hotel is the correct choice.
- **HT-ht02-h12**: When **a** is true, Songting Hotel is incorrect (Qinglan is likely correct).

## Execution Checklist
1. Parse trip details to determine truth values for conditions a-f:
   - **a**: Is the meeting strictly before 09:00 on the day after check-in? (True for 08:30)
   - **b**: Is the final intercity leg a train? (True for high-speed train)
   - **c**: Are there ≥3 consecutive nights? (True for 3 nights)
   - **d**: Is arrival ≥22:00 on check-in date? (True for 23:00)
   - **e**: Is this the lead guest's first visit? (True)
   - **f**: Are ≥2 people traveling? (True)
2. Evaluate conditions in order:
   - **a** is true (meeting at 08:30) → Select Qinglan Hotel (HT-ht02-h05).
   - If **a** were false, check **b** and **c** (train + 3 nights) → Avoid Songting Hotel (HT-ht02-h11).
   - If **d** and **e** were true, ensure **a** is not prioritized incorrectly (HT-ht02-h12).
3. Confirm no higher-priority condition was overlooked.

## Cautions
- Conditions are interdependent and must be evaluated in strict order (a > b > c > d > e > f).
- The mapping between conditions and hotels is not explicitly defined in the task; rely on historical examples (e.g., HT-ht02-h05).
- Default hotel is only used when all conditions are false (not applicable here).
- Ensure that **a** is correctly identified as true (meeting at 08:30 is strictly before 09:00).

Current observations and environment feedback always override this skill.