# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a, b, and c in sequence. If all conditions fail, use the default hotel selection.

## Possible Strategies
1. **Check Condition a**: Determine if the meeting starts strictly before 09:00 on the day after check-in. If true, apply priority rules (Yunbo > Qinglan > Songting) and exclude Hechuan Hotel.
2. **Check Condition b**: Verify if the lead guest's intercity leg is by train. If true, prioritize Songting Hotel.
3. **Check Condition c**: Confirm if the booking covers at least three consecutive nights. If true, select Qinglan Hotel.
4. **Default Selection**: If all conditions fail, use the default hotel based on remaining criteria (e.g., arrival time, lead guest's first visit status, and group size).

## Retrieved Lessons
- **Condition a priority rules**: When a meeting starts before 09:00, prioritize Yunbo Hotel (highest), followed by Qinglan, and exclude Hechuan.
- **Train arrival (b)**: If the lead guest arrives by train, Songting Hotel is prioritized.
- **Three-night stay (c)**: A booking covering three consecutive nights selects Qinglan Hotel.
- **Exclusion of Hechuan Hotel**: Hechuan is excluded only when condition a is true.

## Execution Checklist
1. **Check Meeting Time (Condition a)**:
   - The first meeting starts at 09:10, which is after 09:00. **Condition a is false**.
2. **Check Intercity Transport (Condition b)**:
   - The lead guest arrives by car, not train. **Condition b is false**.
3. **Check Stay Duration (Condition c)**:
   - The trip is for 2 consecutive nights. **Condition c is false**.
4. **Evaluate Default Selection**:
   - Since all conditions (a, b, c) are false, apply default logic.
   - **Arrival Time (Condition d)**: The lead guest arrives at 23:10, which is after 22:00. **Condition d is true**.
   - **Lead Guest's First Visit (e)**: The lead guest has visited before. **Condition e is false**.
   - **Group Size (f)**: The lead guest is traveling alone. **Condition f is false**.
   - **Default Hotel**: Based on the absence of conditions a, b, or c being true and the availability of all four hotels, the default selection is **Hechuan Hotel** (not excluded by any conditions).

## Cautions
- **Condition d (arrival time)**: While condition d is true, it is not part of the initial three conditions and does not directly influence the selection unless all three conditions fail.
- **Exclusion Rules**: Hechuan Hotel is only excluded when condition a is true. Since condition a is false, it remains a valid option.
- **Default Logic**: The default selection assumes no additional constraints beyond the evaluated conditions. Ensure all hotels are within budget and available as stated.

Current observations and environment feedback always override this skill.