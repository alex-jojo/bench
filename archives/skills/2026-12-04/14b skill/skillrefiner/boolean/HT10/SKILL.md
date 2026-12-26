## Booking Procedure
Read the trip and submit one exact hotel name from the options: [Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel].

## Company Evidence
Use the following priority rules:
1. If the booking covers at least three consecutive nights (c = true), select **Qinglan Hotel** immediately, overriding all other conditions.
2. Otherwise, evaluate conditions in the order: **a → e → d**.
   - If **a** is true (meeting starts before 09:00 the day after check-in), select **Songting Hotel**.
   - If **e** is true (first visit to destination), select **Hechuan Hotel**.
   - If **d** is true (arrival at/after 22:00 on check-in date), select **Qinglan Hotel**.
3. If none of a, e, or d are true, use **Yunbo Hotel** as the default.

## References
- Condition **c** takes absolute priority over all others.
- Once the first applicable condition is found, no further conditions are evaluated.