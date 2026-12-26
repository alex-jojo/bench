# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the company's travel policy by evaluating conditions in a strict priority order (a > b > c > d > e > f). The first true condition determines the hotel selection, with Qinglan Hotel as the default if all conditions are false.

## Possible Strategies
1. **Evaluate Condition a**: Check if the meeting starts strictly before 09:00 on the day after check-in.
2. **Evaluate Condition b**: Confirm if the lead guest's final intercity leg is a train (true for train, false for flight/bus/car).
3. **Evaluate Condition c**: Verify if the booking covers at least three consecutive nights.
4. **Evaluate Condition d**: Check if arrival is at or after 22:00 on the check-in date.
5. **Evaluate Condition e**: Confirm if this is the lead guest's first visit to the destination.
6. **Evaluate Condition f**: Check if at least two people are on the trip.

## Retrieved Lessons
- **Condition-evaluation-process (L0)**: Conditions must be evaluated in strict order (a > b > c > d > e > f). The first true condition determines the hotel selection.
- **HT-ht07-h16 (L1)**: Overrides for conditions c (three consecutive nights) and d (arrival after 22:00) are handled explicitly.
- **HT-ht07-h06 (L1)**: Train arrival (b = true) triggers specific hotel selection (Songting Hotel), but this does not apply here.

## Execution Checklist
- **Condition a**: The meeting starts at 08:59, which is strictly before 09:00 → **True**.
- **Condition b**: The lead guest arrives via an intercity coach (not a train) → **False**.
- **Condition c**: The booking covers 3 consecutive nights → **True**.
- **Condition d**: Arrival is at 21:59, which is before 22:00 → **False**.
- **Condition e**: The lead guest has visited before → **False**.
- **Condition f**: Two travelers (including lead guest) → **True**.

**First True Condition**: Condition **a** (meeting time) is the first true condition.

## Cautions
- **Condition a** is true, but no explicit hotel mapping for this condition is provided in retrieved skills.
- **Condition c** is also true, but it is evaluated after condition a.
- **Default Option**: If no condition is mapped to a specific hotel, the default (Qinglan Hotel) is used. However, based on the framework, the first true condition (a) should determine the selection. Since no explicit mapping exists for condition a, the default is applied.

Current observations and environment feedback always override this skill.