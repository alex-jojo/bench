

## Condition Evaluation Rules
1. Check if meeting starts strictly before 09:00 (a) using trip's first meeting time
2. If false, check if final intercity leg is train (b) - train (all types) = true, flight/car/bus = false
3. If false, check 3+ consecutive nights (c) using stay duration
4. Default to remaining options if all false

## Fact Mapping Guide
- 'conventional passenger train' → condition b true
- 'flight'/'car'/'bus' → condition b false
- 'first visit' → condition e true
- 'arrival time ≥22:00' → condition d true
- 'taxi arrival' → final intercity leg = car
- '3+ nights' → condition c true

## Hotel Selection Mapping
- Condition a true → Songting Hotel
- Condition b true → Yunbo Hotel
- Condition c true → Hechuan Hotel
- All false → Qinglan Hotel

## Arrival Time Tiebreaker
If multiple conditions are true, prioritize hotels matching arrival time (d) ≥ 22:00 on check-in date.
