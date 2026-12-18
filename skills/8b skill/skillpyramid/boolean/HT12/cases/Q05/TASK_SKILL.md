# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. **Check condition a**: Determine if the meeting starts strictly before 09:00 on the day after check-in. In this case, the meeting starts at 09:30, so condition a is false.
2. **Check condition b**: Verify if the lead guest's intercity leg is by train. The planned route is a flight, so condition b is false.
3. **Check condition c**: Confirm if the booking covers at least three consecutive nights. The stay is for 3 nights, so condition c is true.
4. **Select hotel for condition c**: Since condition c is the first true condition, select the hotel associated with this condition.
5. **Default fallback**: If all conditions were false, use Qinglan Hotel as the default.

## Retrieved Lessons
- **condition-priority-hotel-assignment**: Use a → b → c priority with Qinglan Hotel as default. Conditions must be evaluated in fixed priority order, and the hotel selection corresponds to the first true condition.

## Execution Checklist
- **Condition a**: Meeting starts at 09:30 → false.
- **Condition b**: Flight into city → false.
- **Condition c**: 3 consecutive nights → true.
- **Select hotel for condition c**: Hechuan Hotel (based on condition mapping).
- **Verify**: Ensure no other conditions override and default is only used if all conditions are false.

## Cautions
- Assumes conditions map directly to hotel options. If condition mappings are unclear, use the default (Qinglan Hotel) as a safety measure.
- Ensure the evaluation order strictly follows a → b → c. Do not skip or reorder conditions.
- If feedback rules out a hotel for a condition, re-evaluate the mapping and adjust selection accordingly.

Current observations and environment feedback always override this skill.