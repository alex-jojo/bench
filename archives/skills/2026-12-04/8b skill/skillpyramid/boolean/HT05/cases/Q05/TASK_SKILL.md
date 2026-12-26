# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on predefined conditions and company travel policy.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) sequentially. The first true condition determines the hotel.
2. **Prioritize Condition a**: If the meeting starts strictly before 09:00 on the day after check-in, select **Qinglan Hotel** (supported by HT-ht05-h02 and HT-ht05-h20).
3. **Handle Conflicts**: If multiple conditions are true, the first evaluated condition (a > b > c) takes precedence. For example, if a is true, ignore b and c.

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: 
  - HT-ht05-h02 and HT-ht05-h20 confirm **Qinglan Hotel** is selected when a is true.
  - HT-ht05-h11 conflicts with this, but its relevance score is lower (0.881 vs. 1.000 for HT-ht05-h02).
- **Condition b (train arrival)**: 
  - HT-ht05-h16 and HT-ht05-h05 conflict (Yunbo vs. Hechuan Hotel), but HT-ht05-h16 has higher relevance (0.955 vs. 0.925).
- **Condition c (three consecutive nights)**: 
  - No direct mapping to a specific hotel in retrieved skills.

## Execution Checklist
1. **Check Meeting Time**: Confirm the first meeting starts strictly before 09:00 (e.g., 08:20). If true, select **Qinglan Hotel**.
2. **Verify Arrival Method**: If the lead guest arrives by train (condition b is true), prioritize this over condition a (if a is false).
3. **Confirm Stay Duration**: If the booking covers at least three consecutive nights (condition c is true), this overrides earlier conditions if a and b are false.
4. **Default Case**: If all conditions a–c are false, use the default (not specified in retrieved skills).

## Cautions
- **Conflicting Skills**: HT-ht05-h11 and HT-ht05-h16 provide conflicting results for condition a and b. Prioritize higher relevance scores (e.g., HT-ht05-h02 for a).
- **Arrival Time**: Condition d (arrival after 22:00) is not evaluated if a or b is true. Only apply d if all a–c are false.
- **First Visit**: If the lead guest has visited before (e = true), this may influence the default selection but is not explicitly mapped in retrieved skills.

Current observations and environment feedback always override this skill.