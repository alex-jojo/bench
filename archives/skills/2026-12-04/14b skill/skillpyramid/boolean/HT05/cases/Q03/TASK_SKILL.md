# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip itinerary by evaluating six predefined conditions in a fixed priority order.

## Possible Strategies
Evaluate conditions in the sequence: a (meeting time) > c (nights) > d (arrival time) > e (first visit) > b (train arrival) > f (group size). The first true condition determines the hotel selection.

## Retrieved Lessons
- hotel-selection-condition-evaluator: Provides the hierarchical framework for condition evaluation
- hotel-selection-condition-framework: Defines the ordered priority for condition evaluation
- HT-ht05-h09: Suggests that early meetings (a) map to Songting Hotel

## Execution Checklist
1. **Check Condition a**: Is the first meeting strictly before 09:00 on the morning after check-in? (True in this case)
2. **Check Condition c**: Does the booking cover at least three consecutive nights? (True)
3. **Check Condition d**: Is arrival at or after 22:00 on check-in date? (False)
4. **Check Condition e**: Is this the lead guest's first visit? (False)
5. **Check Condition b**: Is the final intercity leg a train? (True)
6. **Check Condition f**: Are there at least two travelers? (True)

Based on the retrieved skill HT-ht05-h09, when condition a is true, Songting Hotel is selected. However, if condition b (train arrival) is true and condition c (nights) is also true, HT-ht05-h08 suggests Yunbo Hotel might be selected. Given the priority order and the fact that condition a is true, Songting Hotel is the most appropriate selection.

## Cautions
- Conditions must be evaluated in the exact order: a > c > d > e > b > f
- Hotel mappings are instance-specific and may vary
- The default hotel (Yunbo Hotel) is used only when all conditions are false
- Verify condition-to-hotel mappings from instance-specific rules

Current observations and environment feedback always override this skill.