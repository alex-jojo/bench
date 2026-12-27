# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy by evaluating specific conditions related to arrival time, meeting schedule, transportation method, and visit frequency.

## Possible Strategies
Evaluate the conditions a, b, c, d, e, f in order. If any condition is true, select the corresponding hotel. If none are true, use the default option.

## Retrieved Lessons
- HT-ht10-h18: When a meeting is scheduled strictly before 09:00 on the morning after check-in (condition a is true) and the lead guest is traveling alone (f is false), the required hotel is Yunbo Hotel.
- HT-ht10-h15: When the hotel arrival is at or after 22:00 on the check-in date (condition d is true), the contract hotel is not Hechuan Hotel.
- HT-ht10-h17: When the lead guest arrives by train (condition b is true), the hotel is determined by the train arrival rule. If the submitted label was incorrect, the correct hotel is likely Yunbo Hotel.
- HT-ht10-h08: If condition a (meeting starts before 09:00) is true, the contract hotel is Qinglan Hotel.

## Execution Checklist
1. **Check arrival time**: The lead guest arrives at 19:30 on the check-in date, which is before 22:00, making condition d false.
2. **Check meeting time**: The first meeting is at 09:30, which is after 09:00, making condition a false.
3. **Check transportation method**: The planned route is a flight, making condition b false.
4. **Check trip size**: Only the lead guest is traveling, making condition f false.
5. **Check first visit**: The lead guest is visiting the city for the first time, making condition e true.
6. **Check stay duration**: The stay is for one night, making condition c false.

Since none of the conditions a, b, c, or d are true, the default option (Qinglan Hotel) is used.

## Cautions
- Ensure conditions are evaluated in the correct order and that all facts are applied as per the task structure.
- The default option is only used when none of the conditions are met.
- The correct hotel selection may depend on additional factors not explicitly covered in the conditions.