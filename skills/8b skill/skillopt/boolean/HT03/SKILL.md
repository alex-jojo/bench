

## Ordered Conditions
1. a = meeting before 09:00 → Songting Hotel
2. e = first visit → Yunbo Hotel
3. d = arrival after 22:00 → Qinglan Hotel
4. c = 3+ nights → Hechuan Hotel
Default → Qinglan Hotel

## Dependencies
- a requires meeting before 09:00
- e requires first visit
- d requires arrival after 22:00
- c requires 3+ consecutive nights
- b requires train intercity leg (true for train, false for coach/flight/car)
- f requires at least two people

## Selection Constraints
- Evaluate a → e → d → c in order
- Hotels are uniquely assigned to conditions
- Default (all false) selects Qinglan Hotel
