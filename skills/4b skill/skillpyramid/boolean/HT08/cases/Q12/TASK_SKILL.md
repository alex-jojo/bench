# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival time, mode of transport, group size, and meeting times.

## Possible Strategies
Evaluate the three conditions (a, b, c) in order. If any condition is true, use the corresponding hotel selection rule. If none are true, use the default.

## Retrieved Lessons
- HT-ht08-h18: When the default condition (d) is true (arrival at or after 22:00 on check-in date), the hotel is selected based on the lead guest's first visit status (e) and group size (f). This skill delegates to the train-arrival-to-yunbo-hotel skill when condition b (train arrival) is true.
- HT-ht08-h10: Select Hechuan Hotel when the lead guest is visiting for the first time (e = true) and arrives at or after 22:00 (d = true), after confirming train arrival (b) does not override this rule.
- train-arrival-to-yunbo-hotel: Select Yunbo Hotel specifically when the lead guest arrives by train (condition b is true), ensuring consistent application of the validated rule for train arrivals.
- HT-ht08-h13: Delegate hotel selection to the validated rule for train arrivals, ensuring consistency with the shared reusable skill.

## Execution Checklist
1. **Check condition a (meeting before 09:00):** The meeting starts at 09:00, which is not before 09:00. Condition a is **false**.
2. **Check condition b (train arrival):** The lead guest arrives by coach, not train. Condition b is **false**.
3. **Check condition c (booking covers three nights):** The booking is for 3 consecutive nights. Condition c is **true**.
4. **Evaluate condition c (booking covers three nights):** Since condition c is true, the hotel is selected based on this condition. However, the retrieved skills do not explicitly define the hotel for condition c. The default is used only if all three conditions are false.
5. **Check condition d (arrival at or after 22:00):** The arrival is at 22:00, which meets the cutoff. Condition d is **true**.
6. **Check condition e (first visit):** The lead guest has visited before. Condition e is **false**.
7. **Check condition f (group size):** There are two travelers. Condition f is **true**.

## Cautions
- Ensure the correct conditions are evaluated in order and that the default is used only when all three conditions are false.
- Verify that all six facts are used exactly once across the conditions.
- If condition b (train arrival) is true, delegate to the train-arrival-to-yunbo-hotel skill. In this case, condition b is false, so the default rule applies.
- If condition c is true, the hotel is selected based on the booking covering three nights. However, the retrieved skills do not explicitly define the hotel for condition c. The default is used when all three conditions are false.

Current observations and environment feedback always override this skill.