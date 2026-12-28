# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the hotel based on the lead guest's train arrival (condition b) when it is the first true condition among a, b, c, d, e, or f.

## Possible Strategies
1. Check if condition a (meeting before 09:00) is true. If true, select Qinglan Hotel.
2. Check if condition b (train arrival) is true. If true, delegate to [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on first true condition].
3. If condition b is true and is the first true condition, select Songting Hotel.
4. If condition b is false, evaluate conditions c (three consecutive nights), d (arrival after 22:00), e (first visit), and f (group size) in order.

## Retrieved Lessons
- HT-ht03-h17: Delegates to train-arrival-songting-selection when condition b is true and is the first true condition.
- HT-ht03-h10: Selects Songting Hotel when condition b and d are both true (arrival after 22:00), but d is false here.
- HT-ht03-h07: Prioritizes condition b (train arrival) when it is the first true condition.

## Execution Checklist
- Check if condition a (meeting before 09:00) is true. The meeting starts at 09:10, so condition a is false.
- Check if condition b (train arrival) is true. The lead guest arrives by train, so condition b is true.
- Since condition b is true and is the first true condition, delegate to train-arrival-songting-selection.
- Confirm that the train-arrival-songting-selection skill selects Songting Hotel when condition b is true and is the first true condition.

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f).
- Prioritize condition b (train arrival) when it is the first true condition.
- If condition b is true but d (arrival after 22:00) is false, select Songting Hotel based on condition b.
- The lead guest being alone (condition f is false) does not override condition b if it is the first true condition.

## Reuse Plan
[reuse skill: train-arrival-songting-selection | when: the workflow needs train-arrival-songting-selection | provides: Selects Songting Hotel when the lead guest arrives by train (condition b is true) and it is the first true condition.]