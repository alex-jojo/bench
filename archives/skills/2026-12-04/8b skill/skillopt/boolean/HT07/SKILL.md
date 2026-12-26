

## Condition Evaluation Rules
1. Check condition a (meeting time < 09:00) first. If true, select Qinglan Hotel.
2. If a is false, check condition b (train intercity leg). If true, select Yunbo Hotel.
3. If b is false, check condition c (3+ nights). If true, select Hechuan Hotel.
4. If all conditions false, select default hotel (Qinglan Hotel) as fallback.

## Fact Mapping Guide
- Arrival time <22:00 → condition d false
- Flight/train distinction for condition b
- First visit status for condition e
- Group size for condition f

## Condition Evaluation Priority
Always evaluate conditions in this order: a (meeting time) > b (intercity leg) > c (nights). Use the first true condition to select the hotel. When both a and b are true, prioritize a over b.

## Time Priority
Prioritize arrival time (d) and meeting time (a) checks, as they directly impact hotel selection criteria. Evaluate d before c in the condition sequence.
