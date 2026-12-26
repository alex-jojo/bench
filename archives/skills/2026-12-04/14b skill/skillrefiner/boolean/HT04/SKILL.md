---
name: hotel-booking
description: Choose a hotel for a company business trip based on strict condition evaluation order.

## Booking Procedure
Evaluate conditions **strictly in this order**: a → b → c → d → e → f. Select the hotel corresponding to the **first true condition**. If no conditions are true, default to **Hechuan Hotel**.

## Company Evidence
- If **a** is true (meeting starts before 09:00 the day after check-in), select **Songting Hotel** immediately.
- If **b AND d** are true (train arrival + arrival after 22:00), select **Qinglan Hotel**.
- If **e** is true (first visit to destination), select **Songting Hotel**.
- Default to **Hechuan Hotel** if no conditions apply.

## References
Consult linked notes only when their description explicitly matches the trip scenario.
---

**Key Rules:**
- Conditions must be evaluated **sequentially**; do not skip or reorder.
- Only the **first true condition** determines the selection.
- **Songting Hotel** takes priority over other options when **a** or **e** is true.
- **Qinglan Hotel** is selected **only if** **b AND d** are both true and **a**/e are false.
- **Hechuan Hotel** is the fallback when no conditions match.