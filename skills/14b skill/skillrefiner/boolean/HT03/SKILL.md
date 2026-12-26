---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Rules
1. **If (b = true) AND (c = false):** Select **Songting Hotel**.
   - *Exception:* If (b = true) AND (c = true), **do not** select Songting Hotel (e.g., HT03/H04, HT03/H19).
2. **If (d = true):** Select **Yunbo Hotel** (e.g., HT03/H02, HT03/H11, HT03/H20).
3. **If (a = true):** 
   - If (e = true): Select **Songting Hotel** (e.g., HT03/H09, HT03/H08, HT03/H10).
   - If (e = false): Select **Hechuan Hotel** (e.g., HT03/H16).
4. **Default:** Select **Yunbo Hotel** when all above conditions are false (e.g., HT03/H18).

## Key Exceptions
- **Songting Hotel** is invalid if (b = true) AND (c = true) (HT03/H04, HT03/H19).
- **Qinglan Hotel** is never selected when (b = true) (HT03/H14).
- **Hechuan Hotel** is not the default when (a, b, c) are all false (HT03/H18).
