

## Condition Evaluation Priority
Evaluate conditions in this strict order: a → b → c → default. Use the first true condition encountered.

## Condition-to-Hotel Mapping
- If condition **a** is true (meeting before 09:00), select **Yunbo Hotel**.
- If condition **b** is true (train as final leg), select **Hechuan Hotel**.
- If condition **c** is true (≥3 nights), select **Qinglan Hotel**.
- If all conditions are false, use **Songting Hotel** as default.

## Default Fallback Logic
Only use the default hotel when all three conditions (a, b, c) are explicitly false. Verify this by cross-checking all facts against the conditions.

## Conflict Resolution
If multiple conditions could apply, only the first true condition in sequence determines the selection. Never evaluate conditions out of order or assume simultaneous truth of mutually exclusive facts like a and d.
