# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on trip conditions and company policy by evaluating the first true condition among a (early meeting), b (train arrival), c (three-night stay), and d (arrival time).

## Possible Strategies
1. **Check Condition a**: Determine if the first meeting starts strictly before 09:00 on the day after check-in. If true, select the hotel associated with this condition.
2. **Verify Condition b**: Confirm if the lead guest arrived via train (high-speed or conventional). If true, select the hotel associated with train arrival.
3. **Confirm Condition c**: Ensure the stay covers at least three consecutive nights. If true, select the hotel linked to this condition.
4. **Check Condition d**: Verify if the arrival time is after 22:00 on the check-in date. If true, select the hotel associated with late arrival.

## Retrieved Lessons
- **Condition b (Train Arrival)**: 
  - HT-ht07-h06: Train arrival (b = true) selects **Songting Hotel**.
  - HT-ht07-h14: Train arrival (b = true) selects **Hechuan Hotel**.
  - HT-ht07-h19: Meeting time (a = true) rules out Qinglan Hotel.
- **Condition a (Early Meeting)**: HT-ht07-h18 confirms that if a is true, Qinglan Hotel is invalid.
- **Condition c (Three-Night Stay)**: HT-ht07-h10 indicates that three consecutive nights (c = true) may align with Songting or Hechuan Hotel, depending on other conditions.

## Execution Checklist
1. **Check Meeting Time (Condition a)**: 
   - If the first meeting starts strictly before 09:00 (e.g., 08:59), select the hotel associated with **a** (e.g., **Qinglan Hotel** is invalid if a is true).
2. **Verify Intercity Travel (Condition b)**: 
   - If the lead guest arrives via train (high-speed or conventional), prioritize **b**. 
   - If **b = true**, select **Hechuan Hotel** (per HT-ht07-h14) unless the train is explicitly high-speed, which would align with **Songting Hotel** (HT-ht07-h06).
3. **Confirm Stay Duration (Condition c)**: 
   - If the stay is at least three consecutive nights (e.g., 5 nights), evaluate **c**. However, **b** takes precedence if true.
4. **Check Arrival Time (Condition d)**: 
   - If arrival is at or after 22:00 (e.g., 23:10), consider **d**. This condition may override others if **a**, **b**, or **c** are false.

## Cautions
- **Conflicting Mappings for Condition b**: HT-ht07-h06 and HT-ht07-h14 suggest different hotels for train arrival. Resolve by confirming if the train is high-speed (Songting Hotel) or conventional (Hechuan Hotel).
- **Overriding Conditions**: Condition **a** (early meeting) or **d** (late arrival) may override **b** or **c** if they are the first true condition.
- **Default Option**: If all conditions are false, use the default hotel (e.g., Qinglan Hotel, but HT-ht07-h18 rules this out if **a** is true).

Current observations and environment feedback always override this skill.