# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel by evaluating six trip attributes (a-f) in a predefined order, selecting the first true condition and mapping it to a specific hotel using lower-level skills.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f, using the trip itinerary data to check each condition. Select the first true condition and apply the corresponding hotel selection rule. If no conditions are true, apply the default hotel selection rule.

## Retrieved Lessons
- hotel-selection-condition-evaluator: Evaluates conditions a-f in sequence to identify the first true condition that maps to a hotel option.
- HT-ht11-h17: When condition a is true, the hotel is not Yunbo Hotel.
- HT-ht11-h05: When condition a is true and e is false, the hotel is not Hechuan Hotel.

## Execution Checklist
1. **Parse trip details** to extract arrival time, meeting time, travel method, visit status, and party size.
2. **Evaluate conditions** in sequence:
   - **a**: Check if meeting starts before 09:00 on the morning after check-in. In this case, the meeting is at 14:00, so a is false.
   - **b**: Check if the final intercity leg is a train (high-speed or conventional). The lead guest traveled by high-speed train, so b is true.
   - **c**: Check if the booking covers at least three consecutive nights. The trip is one night, so c is false.
   - **d**: Check if arrival is at or after 22:00 on check-in date. Arrival is at 20:40, so d is false.
   - **e**: Check if this is the lead guest's first visit. The lead guest has visited before, so e is false.
   - **f**: Check if at least two people are on the trip. Three travelers, so f is true.
3. **Select the first true condition**. In this case, condition b is true.
4. **Map the first true condition to a hotel**. Based on the retrieved skills, condition b (train arrival) likely maps to a specific hotel. However, explicit mappings are not provided in the current task context, so the default hotel is used if no explicit mapping exists.
5. **Default hotel selection** if all conditions are false. In this case, condition b is true, so the default is not used.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c → d → e → f).
- Verify that the mapping between conditions and hotel options is correctly applied, even if not explicitly stated in the task context.
- Confirm that the default hotel is used only when all conditions are false.

Current observations and environment feedback always override this skill.