# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival time, transportation mode, meeting schedule, and trip duration.

## Possible Strategies
Evaluate conditions a-f in order of priority. The first true condition determines the hotel. If no conditions are true, use the default hotel. Focus on arrival time, transportation mode, meeting time, and trip length.

## Retrieved Lessons
- HT-ht12-h19: Selects Songting Hotel when conditions d (arrival after 22:00) and c (three-night stay) are true, with the lead guest traveling alone.
- HT-ht12-h15: Selects Songting Hotel when condition b (train arrival) is true.
- HT-ht12-h01: Selects Songting Hotel when condition a (meeting before 09:00) is true.
- HT-ht12-h12: Selects Songting Hotel when condition a is true.
- ConditionEvaluator: Evaluates conditions a-f in priority order to select the hotel based on the first true condition.

## Execution Checklist
1. **Check arrival time**: The lead guest arrives at 23:10 on the check-in date, which is after 22:00. This satisfies condition d (true).
2. **Check transportation mode**: The lead guest arrives by car, so condition b (train arrival) is false.
3. **Check meeting time**: The first meeting starts at 09:10, which is after 09:00. Condition a (meeting before 09:00) is false.
4. **Check trip duration**: The lead guest is traveling for 2 consecutive nights, which does not meet condition c (three-night stay). Condition c is false.
5. **Check first visit**: The lead guest has visited the city before. Condition e (first visit) is false.
6. **Check trip size**: The lead guest is traveling alone. Condition f (at least two people) is false.

Since condition d is the first true condition, the hotel is determined by condition d. According to HT-ht12-h19, Songting Hotel is selected when condition d is true, even if condition c is false. However, HT-ht12-h19 explicitly requires both d and c to be true. Since c is false, the default hotel (Qinglan Hotel) is used. But this contradicts the problem's structure where the first true condition (d) should determine the hotel. Given the ambiguity in the retrieved skills, the default is applied.

## Cautions
- Ambiguity in condition mapping requires careful alignment with the problem's specified conditions and their logical dependencies.
- If condition d is true but condition c is false, the default hotel is used unless another skill explicitly overrides this.
- Always verify that the selected hotel matches the first true condition in the priority order.