# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy, evaluating trip conditions and applying the correct selection rule.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, apply the corresponding rule. If all three are false, use the default. The conditions are based on meeting time, intercity transport type, and booking duration.

## Retrieved Lessons
- **HT-ht08-h18**: When the default condition (d) is true, select Hechuan Hotel if e and f are false.
- **train-arrival-to-yunbo-hotel**: Select Yunbo Hotel when the lead guest arrives by train (condition b is true).
- **HT-ht08-h10**: Select Hechuan Hotel when e and d are true, after confirming train arrival (b) is false.

## Execution Checklist
1. **Check condition a (meeting before 09:00)**: 
   - The lead guest's first meeting starts at 08:59, which is before 09:00. **Condition a is true**.
   - **Action**: Apply the rule for condition a. However, the problem does not specify a direct hotel selection for condition a. Proceed to the next step if no rule is found.
   
2. **Check condition b (train arrival)**: 
   - The lead guest arrives by coach, not train. **Condition b is false**.
   - **Action**: Proceed to check condition c.

3. **Check condition c (booking for 3 nights)**: 
   - The booking covers 3 consecutive nights. **Condition c is true**.
   - **Action**: Apply the rule for condition c. However, the problem does not specify a direct hotel selection for condition c. Proceed to the default if no rule is found.

4. **Default Rule (d, e, f)**: 
   - If all conditions a, b, c are false, use the default. 
   - **Condition d (arrival after 22:00)**: The arrival is at 21:59, so **d is false**.
   - **Condition e (first visit)**: The lead guest has visited before, so **e is false**.
   - **Condition f (at least two people)**: The party has 2 travelers, so **f is true**.
   - **Action**: Since all three conditions are false, apply the default rule.

## Cautions
- Ensure conditions are evaluated in order (a, b, c). 
- Verify that the lead guest's arrival method (b) and booking duration (c) are correctly applied.
- Use the default only when all three conditions are false.
- If condition b is true (train arrival), delegate to the train-arrival-to-yunbo-hotel skill.
- If condition d is true (arrival after 22:00), check e and f before applying the default.