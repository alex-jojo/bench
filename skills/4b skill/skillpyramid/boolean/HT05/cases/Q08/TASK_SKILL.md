# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on conditions related to arrival time, transportation type, meeting times, and stay duration.

## Possible Strategies
Evaluate conditions in order (a, b, c) to determine the hotel. If none are true, use the default. Each condition and default map to a distinct hotel option.

## Retrieved Lessons
- **HT-ht05-h01**: When condition c (3-night stay) is true, the hotel is determined by e (first visit) and d (arrival time). In this case, e is false (visited before), and d is true (arrival at 22:00), leading to Hechuan Hotel.
- **HT-ht05-h11**: When condition a (meeting before 09:00) is true, Hechuan Hotel is selected. However, in this case, a is false (meeting at 09:00).
- **HT-ht05-h13**: When condition b (train arrival) is true and c (3-night stay) is true, Qinglan Hotel is selected. However, in this case, b is false (coach arrival).

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in. In this case, the meeting starts at 09:00, so **a is false**.
2. **Check condition b**: Final intercity leg is a train. In this case, arrival is by coach, so **b is false**.
3. **Check condition c**: Booking covers at least three consecutive nights. This is true (**c is true**).
4. **Check condition d**: Arrival at or after 22:00. This is true (**d is true**).
5. **Check condition e**: First visit to the destination city. This is false (**e is false**).
6. **Check condition f**: At least two people on the trip. This is true (**f is true**).

Since **c** is the first true condition, the hotel is determined by **c**. However, **e** is false and **d** is true, which may influence the selection. The correct hotel is **Hechuan Hotel** based on the 3-night stay and arrival timing.

## Cautions
- Ensure conditions are evaluated in strict order (a, b, c).
- Confirm arrival time and transportation type match the scenario.
- Feedback from previous submissions may override the default selection.