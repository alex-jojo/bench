

## Condition Evaluation Order
1. Check condition a (meeting time) first: strictly before 09:00 triggers selection
2. If a is false, evaluate condition b (intercity transport type) for train vs non-train
3. If b is false, verify condition c (3+ consecutive nights) requirement
4. Use default hotel if all conditions fail

## Hotel Mapping
- Condition a (meeting <09:00): Yunbo Hotel
- Condition b (train arrival): Hechuan Hotel
- Condition c (3+ nights): Songting Hotel
- Default: Qinglan Hotel

## Arrival Time Check
Compare hotel arrival time to 22:00 on the check-in date. Arrival at or after this time satisfies condition d.
