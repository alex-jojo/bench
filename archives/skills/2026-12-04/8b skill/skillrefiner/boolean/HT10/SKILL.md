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
1. **Condition a (meeting starts before 09:00 on day after check-in)** → **Qinglan Hotel**
2. **Condition b (train arrival)** → **Yunbo Hotel**
3. **Condition c (three consecutive nights)** → **Qinglan Hotel**
4. **Default** → **Hechuan Hotel**

### Evaluation Order
Check conditions in sequence: **a → b → c**. Use the first true condition's mapped hotel. If none are true, use the default.