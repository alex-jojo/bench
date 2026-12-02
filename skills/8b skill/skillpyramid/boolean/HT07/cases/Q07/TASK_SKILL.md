# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions in a strict priority order (a > b > c > d > e > f) and mapping the first true condition to its corresponding hotel option. If no conditions are met, use the default option.

## Possible Strategies
1. Evaluate each condition in order of priority.
2. Identify the first true condition.
3. Map the true condition to the corresponding hotel option based on the company's travel policy.

## Retrieved Lessons
- **Condition b (Train Arrival):** When the lead guest arrives by train (b = true) and this condition is the first true among a, b, c, d, e, or f, select **Hechuan Hotel**.
- **Condition Evaluation Process:** Conditions must be evaluated in strict order (a > b > c > d > e > f). The first true condition determines the hotel selection.
- **Default Option:** If all conditions are false, the default hotel is **Qinglan Hotel**.

## Execution Checklist
1. **Check Condition a:** Is the meeting strictly before 09:00 on the day after check-in?  
   - **Result:** False (meeting starts at 09:10).
2. **Check Condition b:** Is the lead guest's final intercity leg a train?  
   - **Result:** True (arriving by intercity train).
3. **Check Condition c:** Does the booking cover at least three consecutive nights?  
   - **Result:** True (5 consecutive nights).
4. **Check Condition d:** Is the arrival at or after 22:00 on the check-in date?  
   - **Result:** True (arrival at 23:10).
5. **Check Condition e:** Is this the lead guest's first visit to the destination?  
   - **Result:** True (first visit).
6. **Check Condition f:** Are there at least two people on the trip?  
   - **Result:** False (lead guest is traveling alone).

**First True Condition:** Condition b (Train Arrival).  
**Mapped Hotel:** Hechuan Hotel (as per HT-ht07-h14).

## Cautions
- Conflicts between retrieved skills (e.g., HT-ht07-h06 vs. HT-ht07-h14) may require prioritizing the most specific condition mapping.
- Ensure the evaluation order strictly follows a > b > c > d > e > f.
- If multiple conditions are true, the first one in the priority list determines the selection.

Current observations and environment feedback always override this skill.