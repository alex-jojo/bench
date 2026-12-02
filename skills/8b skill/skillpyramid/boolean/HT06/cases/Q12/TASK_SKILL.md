# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the first true condition from a predefined set of criteria, following the company's travel policy.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a, b, c, d, e, f sequentially.
2. **Condition a (Meeting Time)**: If the first meeting is strictly before 09:00, select the hotel associated with this condition.
3. **Condition b (Train Arrival)**: If the lead guest arrives via train, select the hotel associated with this condition.
4. **Condition c (Consecutive Nights)**: If the stay covers at least three consecutive nights, select the hotel associated with this condition.
5. **Default (No Conditions Met)**: If all conditions are false, select the default hotel (Songting Hotel).

## Retrieved Lessons
- **Condition b (Train Arrival)**: 
  - If condition `b` is true, select **Qinglan Hotel** (HT-ht06-h15).
  - If condition `b` is the first true condition, select **Yunbo Hotel** (HT-ht06-h11).
- **Condition e (First Visit)**: 
  - If condition `e` is true, select **Hechuan Hotel** (condition-evaluation-hechuan).
- **Default Logic**: 
  - If all conditions are false, select **Songting Hotel** (condition-evaluation).

## Execution Checklist
- **Check Condition a**: Verify if the first meeting starts strictly before 09:00 (e.g., 08:30). If true, select the hotel for condition a.
- **Check Condition b**: Confirm if the lead guest arrives via train. If true, select **Qinglan Hotel** (HT-ht06-h15) or **Yunbo Hotel** (HT-ht06-h11) based on priority.
- **Check Condition c**: Ensure the stay is for at least three consecutive nights. If true, select the hotel for condition c.
- **Check Condition d**: If arrival time is at or after 22:00, select the hotel for condition d.
- **Check Condition e**: If this is the lead guest's first visit, select **Hechuan Hotel**.
- **Check Condition f**: If multiple travelers are present, select the hotel for condition f.
- **Default**: If all conditions are false, select **Songting Hotel**.

## Cautions
- **Condition Order**: Conditions must be evaluated strictly in order (a → b → c → d → e → f). The first true condition overrides all others.
- **Train Arrival Exclusions**: **Yunbo Hotel** is excluded for train arrivals (b = true) in some cases (HT-ht06-h11).
- **First Visit Priority**: If condition e is true and is the first true condition, **Hechuan Hotel** is selected regardless of other conditions.
- **Default Limitation**: The default (Songting Hotel) is only used when all conditions are false.

Current observations and environment feedback always override this skill.