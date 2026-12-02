

## Condition Evaluation Rules
1. Check condition a first: If meeting starts strictly before 09:00, select hotel for condition a
2. If a is false, check condition b: If lead guest's final intercity leg is train, select hotel for condition b
3. If b is false, check condition c: If booking covers ≥3 consecutive nights, select hotel for condition c
4. If all false, use default hotel

## Condition-Hotel Mapping
- Condition a → Qinglan Hotel
- Condition b → Yunbo Hotel
- Condition c → Hechuan Hotel
- Default → Songting Hotel

For arrival time (d), treat 22:00 as strict cutoff: arrival at/after 22:00 on check-in date is true
