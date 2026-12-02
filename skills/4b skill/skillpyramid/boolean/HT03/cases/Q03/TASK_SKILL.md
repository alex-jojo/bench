# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy, evaluating conditions a (early meeting), b (train arrival), and c (three nights) in order. If none are true, use the default (d: arrival after 22:00).

## Possible Strategies
1. Check if the lead guest's meeting starts before 09:00 on the day after check-in (condition a). If true, delegate to the train-arrival-hotel-selection skill if the final leg is a train (condition b).
2. If condition a is false, check if the final leg is a train (condition b). If true, select Hechuan Hotel.
3. If condition b is false, check if the booking covers three consecutive nights (condition c). If true, check if it's the lead guest's first visit (condition e). If both are true, select Hechuan Hotel.
4. If none of the above, use the default (d: arrival after 22:00), which is Qinglan Hotel.

## Retrieved Lessons
- **HT-ht03-h15**: If condition a (meeting before 09:00) is true and condition b (train) is also true, delegate to train-arrival-hotel-selection (Hechuan Hotel).
- **HT-ht03-h16**: If conditions c (three nights) and e (first visit) are true, and condition b (train) is false, select Hechuan Hotel.
- **train-arrival-hotel-selection**: If condition b (train) is true, select Hechuan Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in. In this case, the meeting starts at 08:30, so condition a is true.
2. **Check condition b**: Final intercity leg is a high-speed train (train), so condition b is true.
3. **Delegate to train-arrival-hotel-selection**: Since condition b is true, select Hechuan Hotel as per the train-arrival rule.

## Cautions
- Conditions must be evaluated in strict order. If condition b (train) is true, it overrides other conditions.
- The train-arrival rule (Hechuan Hotel) takes precedence over other conditions when applicable.
- The default (Qinglan Hotel) is only used if all conditions are false.