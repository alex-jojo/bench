

## Condition Evaluation Order
Always evaluate conditions in this strict sequence: a → b → c → default. Stop at the first true condition.

## Condition-Hotel Mapping Rules
- If condition a is true: select **Hechuan Hotel**
- If condition b is true: select **Qinglan Hotel**
- If condition c is true: select **Songting Hotel**
- If no conditions are true: use **Yunbo Hotel** as default

### Condition a
Meeting starts strictly before 09:00 on the morning after check-in date (e.g., 08:30 is true, 09:00 is false)

### Condition b
Final intercity leg is by train (train, high-speed train, or conventional passenger train)
