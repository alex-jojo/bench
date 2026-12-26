# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on the company's travel policy, which evaluates conditions in a specific order: (1) train arrival after 22:00, (2) early meeting, and (3) 3+ nights with group size ≥2.

## Possible Strategies
1. Evaluate conditions in order: first check if arrival is by train after 22:00 (b AND d), then check for early meeting (a), then check for 3+ nights with group ≥2 (c AND f).
2. Use atomic condition checks to validate each criterion.
3. Select the first matching hotel from retrieved rules; default to Qinglan Hotel if no conditions match.

## Retrieved Lessons
- **HT-ht08-h01**: If the lead guest arrives by train **and** arrives at or after 22:00 on the check-in date, select **Yunbo Hotel**.
- **HT-ht08-h15**: If the first meeting after check-in starts strictly before 09:00, select **Songting Hotel**.
- **atomic-condition-check**: Standardized evaluation of individual conditions (a-f) using reusable checks.

## Execution Checklist
1. **Check for train arrival after 22:00** (conditions b and d):
   - Confirm final intercity travel mode is a train (condition b).
   - Confirm arrival time is at or after 22:00 on the check-in date (condition d).
   - If both true, select **Yunbo Hotel**.

2. **If step 1 fails**, check for early meeting (condition a):
   - Confirm the first meeting after check-in starts strictly before 09:00.
   - If true, select **Songting Hotel**.

3. **If step 2 fails**, check for 3+ nights with group size ≥2 (conditions c and f):
   - Confirm booking covers at least three consecutive nights (condition c).
   - Confirm at least two people are on the trip (condition f).
   - If both true, select **Hechuan Hotel**.

4. **If all steps fail**, select the default **Qinglan Hotel**.

## Cautions
- Ensure conditions are evaluated in the correct order (b AND d > a > c AND f).
- The lead guest's travel mode (train) and arrival time (23:10) directly trigger Yunbo Hotel if valid.
- The group size (alone) invalidates condition f, so c AND f will fail.
- Meeting time (08:20) satisfies condition a but only applies if earlier conditions fail.

Current observations and environment feedback always override this skill.