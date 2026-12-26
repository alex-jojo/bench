

## Hotel Selection Rules

1. **Condition a**: If a meeting starts strictly before 09:00 on the morning after check-in, select **Yunbo Hotel**.
2. **Condition d**: If arrival is at or after 22:00 on the check-in date, select **Hechuan Hotel**.
3. **Condition e**: If this is the lead guest's first visit to the city, select **Qinglan Hotel**.
4. **Default**: If none of the above conditions are met, select **Songting Hotel**.

## Condition Evaluation Order
Always evaluate conditions in the specified sequence: Condition 1 → Condition 2 → Condition 3. Use the first true condition; if all are false, apply the default.

## Fact Interpretation Guidelines
- **Arrival Time Cutoff**: 22:00 on check-in date is the strict threshold. Arrivals at or after 22:00 (including 22:00 itself) satisfy condition d.
- **Transport Type**: Trains (including high-speed and conventional) satisfy condition b; flights, buses, and cars do not.

## Default Handling
If all three conditions are false, the default hotel option must be selected without further evaluation.
