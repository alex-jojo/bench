# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip based on the company's travel policy, considering arrival time, transportation mode, and stay duration.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if the lead guest's first meeting starts before 09:00 (a = true).
2. Check if arrival is after 22:00 on check-in date (d = true) and transportation is a train (b = true).
3. Check if the stay is ≥3 consecutive nights (c = true).

## Retrieved Lessons
- **HT-ht06-h03**: If the first meeting starts before 09:00 (a = true), select **Songting Hotel**.
- **HT-ht06-h11**: If arrival is after 22:00 (d = true), transportation is a train (b = true), and stay is ≥3 nights (c = true), select **Yunbo Hotel**.
- **HT-ht06-h17**: If transportation is a train (b = true) and party size is ≥2 (f = true), select **Qinglan Hotel**.
- **HT-ht06-h01**: If all conditions (a, c, d, b, e, f) are false, use the **default fallback to Qinglan Hotel**.

## Execution Checklist
1. **Evaluate Condition a**:
   - If the first meeting starts strictly before 09:00 (a = true), select **Songting Hotel**.
   - This takes precedence over other conditions if true.
2. **Evaluate Condition d and b**:
   - If arrival is after 22:00 (d = true) and transportation is a train (b = true), select **Yunbo Hotel**.
   - This applies only if a is false.
3. **Evaluate Condition c**:
   - If stay is ≥3 consecutive nights (c = true) and no prior conditions are true, select **Qinglan Hotel**.
4. **Default Fallback**:
   - If none of the above conditions are true, select **Qinglan Hotel**.

## Cautions
- **Only the lead guest is traveling** (f = false), which affects conditions that require ≥2 people.
- **Arrival time is 19:30** (d = false), so conditions relying on d being true are not triggered.
- **Meeting starts at 08:30** (a = true), which may override other conditions.
- **Default fallback to Qinglan Hotel** is only used if all conditions (a, c, d, b, e, f) are explicitly false.

Current observations and environment feedback always override this skill.