# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the first true condition (a, b, c, d, e, f) in the evaluation sequence. If no conditions are true, default to Qinglan Hotel.

## Possible Strategies
1. **Condition a**: Check if the meeting starts strictly before 09:00 on the morning after check-in. If true, select Songting Hotel.
2. **Condition b**: Check if the lead guest arrives by train (not coach, flight, or car). If true, select Hechuan Hotel.
3. **Condition c**: Check if the booking covers at least three consecutive nights. If true, select Hechuan Hotel.
4. **Condition d**: Check if arrival is at or after 22:00 on the check-in date. If true, select Hechuan Hotel.
5. **Condition e**: Check if this is the lead guest's first visit. If true, select Hechuan Hotel.
6. **Condition f**: Check if at least two travelers are on the trip. If true, select Hechuan Hotel.
7. **Default**: If no conditions are true, select Qinglan Hotel.

## Retrieved Lessons
- **HT-ht02-h01**: When condition a is true (meeting before 09:00), select Songting Hotel.
- **HT-ht02-h14**: When condition b is true (train arrival), select Hechuan Hotel.
- **HT-ht02-h18**: When condition c is true (3 nights), select Hechuan Hotel.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.
   - If true: Select **Songting Hotel**.
   - If false: Proceed to check condition b.
2. **Check condition b**: Lead guest arrives by train (not coach, flight, or car).
   - If true: Select **Hechuan Hotel**.
   - If false: Proceed to check condition c.
3. **Check condition c**: Booking covers at least three consecutive nights.
   - If true: Select **Hechuan Hotel**.
   - If false: Proceed to check condition d.
4. **Check condition d**: Arrival is at or after 22:00 on the check-in date.
   - If true: Select **Hechuan Hotel**.
   - If false: Proceed to check condition e.
5. **Check condition e**: This is the lead guest's first visit to the destination.
   - If true: Select **Hechuan Hotel**.
   - If false: Proceed to check condition f.
6. **Check condition f**: At least two travelers are on the trip.
   - If true: Select **Hechuan Hotel**.
   - If false: Default to **Qinglan Hotel**.

## Cautions
- **Condition order matters**: Always evaluate conditions in the sequence a → b → c → d → e → f.
- **Priority of conditions**: Condition a takes precedence over all others. If a is true, it overrides subsequent conditions.
- **Arrival time**: For condition d, arrival at 21:59 (before 22:00) is false, so Hechuan is not selected here.
- **Transportation method**: Coach arrival makes condition b false, so Hechuan is not selected via this route.
- **First visit**: Condition e is true, but since a is evaluated first, it takes priority.
- **Group size**: Condition f is true, but again, a is evaluated first, so it overrides.