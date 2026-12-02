

## Condition Evaluation Order
Always evaluate conditions in this sequence: a → b → c → default. Use the first true condition to select the hotel.

## Fact-to-Condition Mapping
- Condition a: Meeting time (strictly before 09:00)
- Condition b: Final intercity leg (train = true, flight/bus/car = false)
- Condition c: Minimum 3 consecutive nights

## Default Hotel Rule
If all conditions (a, b, c) are false, select the default hotel specified in the task structure.

## Hotel Mapping Logic
Each condition (a, b, c) and the default map to one unique hotel:
- **a true**: Select **Songting Hotel**
- **b true**: Select **Yunbo Hotel**
- **c true**: Select **Hechuan Hotel**
- **Default**: Select **Qinglan Hotel**
