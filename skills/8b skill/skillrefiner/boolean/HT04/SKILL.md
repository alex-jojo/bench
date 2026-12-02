name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

---

### Condition Mapping
1. **Condition a (meeting before 09:00)** → Hechuan Hotel (validated in Cluster 0)
2. **Condition e (first visit)** → Songting Hotel (validated in Cluster 1)
3. **Condition b (train arrival)** → Qinglan Hotel (Cluster 1's reinforcement, but with guardrail to exclude Qinglan if a is true)
4. **Condition c (three consecutive nights)** → Yunbo Hotel (default if no prior conditions apply)

### Evaluation Order
Check conditions in sequence: a → b → c → d → e → f. Use the first true condition's mapped hotel. If all fail, use default (Yunbo Hotel).

### Guardrails
- When condition a is true, explicitly exclude Qinglan Hotel.
- Remove explicit mapping of condition b to Hechuan Hotel (Cluster 102 failure).
- Ensure condition e maps to Songting Hotel only when a, b, c, d, and f are false.