# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the trip itinerary by evaluating conditions a (meeting time), c (trip duration), d (arrival time), e (first visit), and f (group size) in priority order. Select the hotel mapped to the first true condition. If all conditions are false, choose the default option.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in.
2. **Evaluate Condition c**: Verify if the booking covers at least three consecutive nights.
3. **Evaluate Condition d**: Confirm if arrival is at or after 22:00 on the check-in date.
4. **Evaluate Condition e**: Determine if this is the lead guest's first visit.
5. **Evaluate Condition f**: Check if at least two people are traveling.

## Retrieved Lessons
- **Condition a (Meeting Time)**: If true, select **Hechuan Hotel** (condition-a-hechuan-hotel) or **Qinglan Hotel** (ht03-h07) based on specific mappings. However, the priority order ensures the first true condition overrides others.
- **Condition d (Arrival Time)**: If true, select **Yunbo Hotel** (HT-ht03-h11).
- **Condition e (First Visit)**: If true, select **Songting Hotel** (HT-ht03-h10) when combined with train arrival (b = true).
- **Default**: If all conditions are false, select **Qinglan Hotel** (condition-evaluation-workflow).

## Execution Checklist
1. **Check Condition a**: The meeting starts at 08:20 (before 09:00), so condition a is **true**.
   - **Action**: Select **Hechuan Hotel** (condition-a-hechuan-hotel) as the first true condition.
2. **Verify Other Conditions**: 
   - **Condition c**: Trip duration is 2 nights (false).
   - **Condition d**: Arrival at 23:10 (after 22:00) is true, but condition a already overrides.
   - **Condition e**: Lead guest has visited before (false).
   - **Condition f**: Two people (true), but condition a is already true.
3. **Final Decision**: Since condition a is true, **Hechuan Hotel** is selected.

## Cautions
- Ensure conditions are evaluated in the exact order a → c → d → e → f.
- Verify all condition parameters against the trip itinerary.
- The default option (Qinglan Hotel) is only used when all conditions are false.
- Conflicts in condition mappings (e.g., condition a) are resolved by the priority order, with the first true condition taking precedence.