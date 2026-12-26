# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on the evaluation of conditions a-f in the specified order, with fallback to a default hotel if no conditions are met.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. Select the hotel associated with the first true condition. If all conditions are false, use the default hotel.

## Retrieved Lessons
- HT-ht03-h20: When condition **b** (train travel) is the first true condition, **Yunbo Hotel** is selected if **c** (three consecutive nights) and **d** (arrival after 22:00) are also true.
- HT-ht03-h12: When **c** (three consecutive nights) and **d** (arrival after 22:00) are true, and **a**, **b**, **e**, **f** are false, **Hechuan Hotel** is selected.
- condition-evaluation-for-hotel-selection: Conditions must be evaluated strictly in the order a → b → c → d → e → f.

## Execution Checklist
1. Evaluate condition **a** (meeting starts before 09:00 on the morning after check-in). If true, select the hotel mapped to **a**.
2. If **a** is false, evaluate **b** (lead guest arrives by train). If true, select **Yunbo Hotel** (as per HT-ht03-h20).
3. If **b** is false, evaluate **c** (three consecutive nights) and **d** (arrival after 22:00). If both are true, select **Hechuan Hotel** (as per HT-ht03-h12).
4. If **c** and **d** are false, evaluate **e** (first visit) and **d** (arrival after 22:00). If both are true, select **Songting Hotel** (as per HT-ht03-h10).
5. If **e** is false, evaluate **f** (group travel). If true, select the hotel mapped to **f**.
6. If all conditions are false, use the default hotel (Qinglan Hotel).

## Cautions
- Ensure strict adherence to the evaluation order: a → b → c → d → e → f.
- Verify that **b** (train travel) includes conventional passenger trains.
- Confirm that **d** (arrival after 22:00) includes times on the check-in date or the following day.
- The default hotel (Qinglan Hotel) is only used when all conditions are false.

Current observations and environment feedback always override this skill.