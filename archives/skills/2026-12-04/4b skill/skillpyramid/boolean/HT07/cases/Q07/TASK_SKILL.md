# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate hotel for a business trip based on the company's travel policy by evaluating specific conditions related to arrival time, transportation mode, meeting times, and trip duration.

## Possible Strategies
1. **Evaluate Conditions in Order**: Check conditions a (meeting time), b (intercity leg type), and c (stay duration) sequentially. The first true condition determines the hotel.
2. **Condition a (Meeting Time)**: If the meeting starts strictly before 09:00 on the morning after check-in, select Songting Hotel.
3. **Condition b (Intercity Leg)**: If the lead guest arrives by train (not flight, bus, or car), and arrives at or after 22:00 on the check-in date, select Hechuan Hotel.
4. **Condition c (Stay Duration)**: If the booking covers at least three consecutive nights, select Hechuan Hotel.
5. **Default**: If none of the conditions apply, select Qinglan Hotel.

## Retrieved Lessons
- **HT-ht07-h14**: If the intercity leg is a train (b = true) and the hotel arrival is at or after 22:00 (d = true), select Hechuan Hotel.
- **HT-ht07-h13**: If the meeting starts before 09:00 (a = true), select Songting Hotel.
- **HT-ht07-h17**: If the meeting starts before 09:00 (a = true), select Hechuan Hotel (conflicting with HT-ht07-h13, but prioritized based on condition order).

## Execution Checklist
1. **Check Condition a**: 
   - Meeting time is strictly before 09:00 on the morning after check-in? 
   - **False** (meeting at 09:10).
2. **Check Condition b**: 
   - Lead guest arrives by train (not flight, bus, or car)? 
   - **True** (train arrival).
   - Hotel arrival time is at or after 22:00 on the check-in date? 
   - **True** (23:10 arrival).
   - **Select Hechuan Hotel** based on condition b and d.
3. **Check Condition c**: 
   - Booking covers at least three consecutive nights? 
   - **True** (5 nights), but condition b is already true, so this step is skipped.
4. **Default**: 
   - If none of the conditions apply, select Qinglan Hotel.

## Cautions
- **Condition Order**: Always evaluate conditions in the specified order (a → b → c). Even if multiple conditions are true, the first true condition takes precedence.
- **Transportation Type**: Condition b is only true for trains (not flights, buses, or cars).
- **Arrival Time**: Condition d is true if arrival is at or after 22:00 on the check-in date.
- **First Visit**: If the lead guest is visiting the city for the first time (e = true), this may influence the selection but is not a direct condition.
- **Trip Duration**: A stay of 5 nights satisfies condition c, but it is only considered if conditions a and b are false.