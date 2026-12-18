# Hotel Selection via Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on the first true condition from a predefined sequence of criteria, with a fallback default when all primary conditions are false.

## Possible Strategies
1. **Evaluate Conditions in Sequence**: Check conditions a (meeting time), b (train arrival), and c (consecutive nights) in order. 
2. **Prioritize First True Condition**: The hotel is determined by the first true condition encountered.
3. **Default Fallback**: If all primary conditions (a, b, c) are false, use the default (Songting Hotel).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: When true, Songting Hotel is invalid (HT-ht04-h17). 
- **Condition e (first visit)**: When true and a is false, Yunbo Hotel is invalid (HT-ht04-h10). 
- **Condition c (3 consecutive nights)**: Validates the stay duration but lacks explicit hotel mapping. 
- **Default Rule**: If a, b, and c are false, Songting Hotel is selected (HT-ht04-h20).

## Execution Checklist
1. **Verify Meeting Time**: Check if the first meeting starts strictly before 09:00 (condition a). In this case, the meeting starts at 09:30, so **a is false**.
2. **Check Intercity Travel**: Confirm the final intercity leg (flight) excludes train-specific policies (condition b). **b is false**.
3. **Confirm Stay Duration**: The stay is 3 consecutive nights, so **c is true**.
4. **Evaluate Arrival Time**: Arrival at 23:00 (after 22:00 cutoff) triggers condition d, but since c is already true, this is secondary.
5. **First Visit Status**: The lead guest is visiting for the first time (**e is true**).
6. **Group Size**: Only one traveler (**f is false**).

## Cautions
- **Flight Arrival (b=false)**: Excludes train-specific policies. 
- **Arrival Time (d=true)**: Valid but secondary to c. 
- **Single Traveler (f=false)**: Affects group-based policies but not this case. 
- **Condition Mapping Ambiguity**: No direct link between c and a specific hotel, but e being true rules out Yunbo Hotel.

Current observations and environment feedback always override this skill.