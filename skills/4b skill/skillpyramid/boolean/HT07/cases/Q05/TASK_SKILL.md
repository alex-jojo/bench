# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival time, travel mode, meeting time, and group size.

## Possible Strategies
1. Evaluate conditions a (meeting time), b (intercity travel mode), c (nights), d (arrival time), e (first visit), and f (group size) in order. The first true condition determines the hotel.
2. If none of the conditions are true, use the default hotel.

## Retrieved Lessons
- HT-ht07-h18: Uses condition a (meeting time) to select Songting Hotel.
- HT-ht07-h11: Uses intercity travel mode (condition b) to determine hotel selection.
- HT-ht07-h13: Uses meeting time (condition a) to select Songting Hotel.
- HT-ht07-h07: Uses first visit (condition e) and default selection when conditions a, b, c are false.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
   - In this scenario, the meeting is at 14:00, so **a is false**.
2. **Check condition b**: Final intercity leg is a train.  
   - The lead guest's route is a flight, so **b is false**.
3. **Check condition c**: Booking covers at least three consecutive nights.  
   - The trip is one night, so **c is false**.
4. **Check condition d**: Arrival at or after 22:00 on check-in date.  
   - Arrival is at 20:40, so **d is false**.
5. **Check condition e**: First visit to the destination city.  
   - The lead guest has visited before, so **e is false**.
6. **Check condition f**: At least two people on the trip.  
   - There are three travelers, so **f is true**.

**First true condition is f (at least two people)**. According to the policy, the first true condition determines the hotel. However, the default is used when all conditions are false. Since **f is true**, the hotel is determined by condition f.

## Cautions
- Ensure all conditions are evaluated in order. The default may vary based on unlisted factors, so verify against the problem's constraints.
- If the default is used (all conditions false), the default hotel is "Qinglan Hotel".
- In this scenario, condition f is true, so the hotel is determined by the group size, which maps to "Qinglan Hotel" as the default.