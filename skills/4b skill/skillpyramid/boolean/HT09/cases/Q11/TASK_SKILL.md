# Hotel Selection Based on Train Arrival and Late Check-in

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel details and company policy, prioritizing train arrivals and late check-ins.

## Possible Strategies
1. Check if the lead guest's final intercity leg is a train (condition **b** is true). If so, select **Hechuan Hotel**.
2. If the lead guest arrives at or after 22:00 on the check-in date (condition **d** is true) and condition **b** is false, select **Songting Hotel**.
3. If no conditions apply, use the default (typically **Qinglan Hotel**).

## Retrieved Lessons
- **HT-ht09-h01**: Select **Hechuan Hotel** when the lead guest arrives by train (condition **b** is true).
- **HT-ht09-h05**: Select **Songting Hotel** when the arrival is at or after 22:00 (condition **d** is true) and condition **b** is false.
- **HT-ht09-h13**: Conditions are evaluated in strict order (a → b → c). Train arrivals (b) take precedence over other conditions.

## Execution Checklist
1. **Check arrival method**: Confirm the lead guest arrives by train (condition **b** is true).
   - If true: Select **Hechuan Hotel**.
   - If false: Proceed to check arrival time (condition **d**).
2. **Check arrival time**: Confirm the lead guest arrives at or after 22:00 on the check-in date (condition **d** is true).
   - If true: Select **Songting Hotel**.
   - If false: Use the default (**Qinglan Hotel**).

## Cautions
- Conditions are evaluated in strict order (a → b → c). Train arrivals (b) override other conditions.
- Late arrivals (d) only apply if condition **b** is false.
- Ensure the lead guest's travel details match the criteria for condition **b** or **d**.
- The lead guest's first visit (e) and trip size (f) are irrelevant for this decision.