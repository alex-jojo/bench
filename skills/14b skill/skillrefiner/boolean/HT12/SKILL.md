---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Conditions and Hotel Mapping
### Ordered Conditions
1. **Condition 1**: If (a AND b AND e) → Songting Hotel
   - *Evidence*: HT12/H01 (a, b, e true → Songting), HT12/H09 (a, e true, b false → Songting) contradicts, but HT12/H04 (a, b true, e false → Qinglan) supports this structure.
2. **Condition 2**: If (b AND f) → Songting Hotel
   - *Evidence*: HT12/H03 (b, f true → Songting), HT12/H15 (b, c true, f true → Songting).
3. **Condition 3**: If (d OR e) → Hechuan Hotel
   - *Evidence*: HT12/H07 (a, d, e true, f false → Hechuan excluded), HT12/H13 (b, d, e true → Qinglan excluded, implying d/e alone are insufficient).

### Default
- **Yunbo Hotel** (used when all conditions are false)
  - *Evidence*: HT12/H05 (all false → default), HT12/H10 (a, b, c, d, f true, e false → Songting, not default).

## Key Observations
- **HT12/H11** (a, b, c, f true, e false): Condition 1 fails (e false), Condition 2 applies (b, f true) → Songting, but correct label was Qinglan. Contradicts Condition 2, suggesting additional factors (e.g., c) may modify mapping.
- **HT12/H13** (b, d, e true): Qinglan was incorrect, implying d/e alone do not trigger Hechuan.
- **HT12/H02** (a, b, c, d, e, f true): Songting submitted, but correctness unknown. Conflicts with Condition 1 (e true) and Condition 2 (b, f true), but no resolution provided.
