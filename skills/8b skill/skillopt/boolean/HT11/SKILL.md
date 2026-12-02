

## Condition Evaluation Order
1. Check if meeting starts strictly before 09:00 (a) - use this condition first
2. Check if intercity leg is train (b) - use this condition second
3. Check for three consecutive nights (c) - use this condition third
4. Default to remaining option if all above are false

## Arrival Time Classification
- Arrival at 22:00 or later on check-in date: true
- Arrival before 22:00: false
- Include time precision (e.g., 22:30 is true, 21:59 is false)

## Hotel Selection Rules
- If a meeting starts strictly before 09:00 on the day after check-in, select Yunbo Hotel.
- If the lead guest's final intercity leg is a train (high-speed or conventional passenger train), select Yunbo Hotel.
- If the booking covers at least three consecutive nights, select Hechuan Hotel.
- Default to Hechuan Hotel if none of the above conditions apply.
