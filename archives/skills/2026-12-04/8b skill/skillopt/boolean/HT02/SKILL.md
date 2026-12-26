

## Condition Evaluation Rules
1. Check condition a (meeting time) first
2. Evaluate condition b (intercity transport type) second
3. Verify condition c (night count) third
4. Use Qinglan Hotel by default if all previous conditions are false

## Fact-Condition Mapping
- Condition b: Only true for train-based intercity travel (high-speed or conventional)
- Condition d: True for arrivals at/after 22:00 on check-in date or 00:20+ on following day
- Condition e: True only for first-time visitors

1. Check if meeting starts strictly before 09:00 (a). If true, select corresponding hotel.

2. If a is false, check if arrival time is at or after 22:00 (d). If true, select corresponding hotel.
