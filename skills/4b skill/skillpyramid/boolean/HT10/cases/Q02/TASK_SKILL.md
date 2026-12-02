# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating specific conditions in order of priority.

## Possible Strategies
1. **Check Condition a**: If the meeting starts before 09:00 on the day after check-in, select **Songting Hotel**.
2. **Check Condition b**: If the lead guest arrives by train, select **Yunbo Hotel**.
3. **Check Condition c**: If the stay covers at least three consecutive nights, select **Hechuan Hotel**.
4. **Check Condition d**: If the arrival is at or after 22:00 on the check-in date, select **Qinglan Hotel**.
5. **Check Condition e**: If this is the lead guest's first visit, prioritize hotels with first-time visit criteria.
6. **Check Condition f**: If there are at least two people on the trip, select a hotel that accommodates multiple guests.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: Select **Songting Hotel** (HT-ht10-h02, HT-ht10-h06).
- **Condition b (train arrival)**: Select **Yunbo Hotel** (HT-ht10-h03, HT-ht10-h09).
- **Condition d (arrival after 22:00)**: Select **Qinglan Hotel** (HT-ht10-h19, HT-ht10-h13).
- **Default (no conditions met)**: Select **Qinglan Hotel** (HT-ht10-h19).

## Execution Checklist
1. **Check Condition a**: 
   - Meeting starts at 08:30 (before 09:00) → **Condition a is true**. 
   - Select **Songting Hotel** as per the policy.
2. **Verify other conditions**:
   - **Condition b (train arrival)**: False (arrival by taxi).
   - **Condition c (three nights)**: False (one night stay).
   - **Condition d (arrival after 22:00)**: True (arrival at 23:00).
   - **Condition e (first visit)**: True.
   - **Condition f (multiple guests)**: False (only one person).

## Cautions
- **Condition priority**: Always evaluate conditions in order (a → b → c → d → e → f). 
- **Ambiguity**: If multiple conditions are true, the first one in the order takes precedence.
- **Default use**: If none of the conditions are met, default to **Qinglan Hotel**.
- **Feedback override**: Current environment feedback always overrides the skill's recommendations.

Current observations and environment feedback always override this skill.