

**Ordered Decision Rules**
1. If a (meeting before 09:00) is true → label: **Songting Hotel** (H03 evidence)
2. If (b AND f) (train arrival + group travel) → label: **Qinglan Hotel** (Patch 2)
3. If (d AND e) (arrival ≥22:00 + first visit) → label: **Yunbo Hotel** (Patch 2 + H01)
Default → label: **Hechuan Hotel** (Patch 2 default)

**Note**: All six facts (a-f) are used exactly once across conditions. Conflict between Patch 1/3 (a→Songting/Hechuan) resolved by H03 evidence.

## Selection Constraints
- **Songting Hotel** is selected when a is true (H03).
- **Qinglan Hotel** is selected when (b AND f) is true (Patch 2).
- **Yunbo Hotel** is selected when (d AND e) is true (Patch 2 + H01).
- **Hechuan Hotel** is the default when all conditions are false (Patch 2).

## Dependency Constraints
- **a** depends on meeting time <09:00.
- **b** requires final leg to be train (not bus/car/flight).
- **d** requires arrival ≥22:00 on check-in date.
- **e** is true for first-time visitors.
- **f** is true for group travel (≥2 people).
- **c** (3+ nights) is implicitly covered by default (Hechuan) when not used in conditions.
