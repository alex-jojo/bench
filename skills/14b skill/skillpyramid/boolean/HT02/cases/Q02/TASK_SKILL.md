# Hotel Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on structured conditions (a-f) and their prioritization.

## Possible Strategies
Evaluate conditions sequentially, prioritizing the first true condition. If no conditions apply, use the default rule.

## Retrieved Lessons
- **hotel-selection-condition-evaluation**: Sequential condition evaluation framework.
- **HT-ht02-h05**: If condition a (meeting before 09:00) is true, select Qinglan Hotel.
- **HT-ht02-h12**: When a, d, e are true, Songting Hotel is invalid.
- **HT-ht02-h08**: Default hotel selection applies when a, d, e are false.

## Execution Checklist
1. **Parse trip details**:
   - **a**: Meeting starts before 09:00 on the day after check-in (False, meeting at 09:00).
   - **b**: Final intercity leg is a train (False, arriving by coach).
   - **c**: Booking covers ≥3 consecutive nights (True).
   - **d**: Arrival at or after 22:00 on check-in date (True, arrival at 22:00).
   - **e**: Lead guest's first visit (True).
   - **f**: ≥2 travelers (True).

2. **Construct three ordered conditions**:
   - Condition 1: **a** (False).
   - Condition 2: **d** (True).
   - Condition 3: **c AND e** (True).

3. **Evaluate conditions in order**:
   - **Condition 1 (a)** is false → proceed.
   - **Condition 2 (d)** is true → select the hotel mapped to **d**.

4. **Map condition outcomes to hotels**:
   - From **HT-ht02-h12**, when **d** is true (arrival at 22:00), **Songting Hotel** is invalid.
   - From **HT-ht02-h05**, when **a** is true, **Qinglan Hotel** is selected.
   - From **HT-ht02-h03**, when **c AND NOT e** is true, **Qinglan Hotel** is invalid. Since **e** is true here, this does not apply.

5. **Select hotel**:
   - **Condition 2 (d)** is the first true condition. Based on **HT-ht02-h12**, **Songting Hotel** is ruled out for this scenario.
   - Remaining options: **Yunbo Hotel**, **Hechuan Hotel**, or **Qinglan Hotel**.
   - From **HT-ht02-h05**, **Qinglan Hotel** is valid when **a** is true, but **a** is false here. However, **HT-ht02-h03** does not rule out **Qinglan Hotel** when **c AND e** are true.
   - **HT-ht02-h11** indicates that when **b AND c** are true, **Songting Hotel** is invalid, but **b** is false here.

6. **Final selection**:
   - Based on **HT-ht02-h12** and **HT-ht02-h05**, **Qinglan Hotel** is a plausible choice when **d** is true and **a** is false, but **HT-ht02-h12** explicitly rules out **Songting Hotel** for this scenario.
   - **Yunbo Hotel** or **Hechuan Hotel** are also possible, but **Qinglan Hotel** aligns with the condition **d** being true and no direct conflicts from retrieved skills.

## Cautions
- **Arrival time comparisons** must use the strict 22:00 cutoff (e.g., 22:00 is true, 21:59 is false).
- **First visit status (e)** may influence condition evaluation.
- **Default hotel selection** should be used only if all conditions are false.
- **Condition mappings** to hotels are inferred from historical feedback and may require additional data for full accuracy.

Current observations and environment feedback always override this skill.