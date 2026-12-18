# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the lead guest's travel conditions, company policy, and the order of condition evaluation (a → b → c).

## Possible Strategies
1. **Check Condition a**: Determine if the meeting starts strictly before 09:00 on the day after check-in. If true, use the associated hotel.
2. **Check Condition b**: If condition a is false, evaluate if the lead guest's final intercity leg is a train (high-speed or conventional). If true, select the corresponding hotel.
3. **Check Condition c**: If conditions a and b are false, verify if the stay includes at least three consecutive nights. If true, use the associated hotel.
4. **Default Option**: If all conditions are false, choose the default hotel.

## Retrieved Lessons
- **Condition b (Train Travel)**: When the lead guest's intercity leg is a high-speed train (b = true), select **Hechuan Hotel**. This is supported by HT-ht07-h14, where the correct label was confirmed despite conflicting earlier examples. Other conditions (a, c, d, e, f) were false or irrelevant, leaving b as the decisive factor.
- **Condition a (Early Meeting)**: If a meeting starts before 09:00 (a = true), avoid **Qinglan Hotel** (HT-ht07-h18). However, this scenario does not apply here as the meeting starts at 09:30.
- **Condition e (First Visit)**: Since the lead guest has visited the city before (e = false), this condition does not override other conditions.

## Execution Checklist
1. **Verify Condition a**: The meeting starts at 09:30, which is after 09:00. **Condition a is false**.
2. **Evaluate Condition b**: The lead guest arrives via a high-speed train. **Condition b is true**. Select **Hechuan Hotel** based on HT-ht07-h14.
3. **Check Condition c**: The stay is for one night. **Condition c is false**.
4. **Default Option**: Not applicable since condition b is true.

## Cautions
- **Conflicting Retrievals**: HT-ht07-h06 and HT-ht07-h14 both reference b = true but suggest different hotels. Prioritize HT-ht07-h14 as it explicitly confirms the selection of Hechuan Hotel in a similar scenario.
- **Condition Order**: Always evaluate conditions in the order a → b → c. Do not skip or reorder conditions.
- **Avoid Qinglan Hotel**: If condition a were true, Qinglan Hotel would be invalid. However, this case does not apply.

Current observations and environment feedback always override this skill.