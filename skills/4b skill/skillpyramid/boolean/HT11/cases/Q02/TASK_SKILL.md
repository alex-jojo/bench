# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the first true condition among a (meeting time), b (arrival mode), and c (stay duration). If none apply, use the default.

## Possible Strategies
1. Check if condition a (meeting starts before 09:00) is true. If yes, select Hechuan Hotel.
2. If condition a is false, check if condition b (train arrival) is true. If yes, select Hechuan Hotel.
3. If condition b is false, check if condition c (3+ nights) is true. If yes, select Hechuan Hotel.
4. If all conditions are false, default to other hotel selection rules.

## Retrieved Lessons
- **HT-ht11-h15**: If condition a (meeting starts at 08:59) is true, select Hechuan Hotel.
- **HT-ht11-h06**: If condition b (train arrival) or c (3+ nights) is true, select Hechuan Hotel.
- **HT-ht11-h11**: If condition a is true, prioritize Hechuan Hotel over other rules.

## Execution Checklist
- **Check condition a**: Meeting starts strictly before 09:00 on the day after check-in.  
  - The meeting starts at 08:30, which is before 09:00 → **true**.
- **Check condition b**: Final intercity leg is a train.  
  - High-speed train → **true**.
- **Check condition c**: Booking covers at least three consecutive nights.  
  - 3-night stay → **true**.
- **Check condition d**: Arrival at or after 22:00.  
  - Arrival at 19:30 → **false**.
- **Check condition e**: First visit to destination.  
  - Lead guest is visiting for the first time → **true**.
- **Check condition f**: At least two travelers.  
  - 2 travelers → **true**.

## Cautions
- **Condition a takes precedence** over b and c. If a is true, Hechuan Hotel is selected.
- **Train arrival (b)** and **3-night stay (c)** both trigger Hechuan Hotel, but a is evaluated first.
- **Default** applies only if all conditions a, b, c are false. In this case, a is true, so default is not used.
- Ensure meeting time is strictly before 09:00 (08:59 is true, 09:00 and 09:10 are false).
- Arrival time (19:30) is before 22:00, so condition d is false.
- First visit (e) and multiple travelers (f) are true but do not override the first true condition.

Current observations and environment feedback always override this skill.