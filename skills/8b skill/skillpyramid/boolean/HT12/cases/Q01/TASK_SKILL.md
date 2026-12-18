# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip by evaluating conditions in priority order (a → b → c) and applying a default if no conditions are met.

## Possible Strategies
1. **Evaluate conditions in strict priority order**: 
   - **Condition a**: Check if the meeting starts strictly before 09:00 (08:59 is true, 09:00 and 09:10 are false). In this case, the meeting starts at 09:00, so **a is false**.
   - **Condition b**: Verify if the lead guest's intercity leg is a train. The lead guest arrived by an intercity coach, so **b is false**.
   - **Condition c**: Confirm if the booking covers at least three consecutive nights. The booking is for 3 consecutive nights, so **c is true**.
2. **Select hotel based on the first true condition**: Since **c is true**, select the hotel mapped to **condition c**.
3. **Default fallback**: If all conditions (a-c) are false, apply the default selection (Qinglan Hotel).

## Retrieved Lessons
- **condition-priority-hotel-assignment**: Uses a → b → c priority with Qinglan Hotel as default. Condition c (three consecutive nights) maps to Songting Hotel in this context.

## Execution Checklist
- **Check meeting time**: Confirm the meeting starts at 09:00 (a is false).
- **Verify arrival method**: Confirm the lead guest arrived by coach (b is false).
- **Confirm stay duration**: Confirm the booking is for 3 consecutive nights (c is true).
- **Select hotel for condition c**: Choose Songting Hotel as it corresponds to condition c.
- **Ensure no conflicting feedback**: Validate that no feedback rules out Songting Hotel for condition c.

## Cautions
- **Condition mapping ambiguity**: Ensure condition c maps to Songting Hotel as per the retrieved skill. If feedback contradicts this, re-evaluate.
- **Priority order adherence**: Conditions must be evaluated in a → b → c order; no overrides allowed.
- **Default fallback**: Only use Qinglan Hotel if all conditions (a-c) are false.

Current observations and environment feedback always override this skill.