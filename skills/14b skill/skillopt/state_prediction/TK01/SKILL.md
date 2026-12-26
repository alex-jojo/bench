

## Valve Delta Rules

**V1 (A-B):**
- HIGH (A > B): [1, 0, 0, 0] (A+1)
- EQUAL (A = B): [0, 1, 0, 0] (B+1)
- LOW (A < B): [0, -1, 0, 0] (B-1)

**V2 (B-C):**
- HIGH (B > C): [0, 1, -1, 0] (B+1, C-1)
- EQUAL (B = C): [0, 0, 1, 0] (C+1)
- LOW (B < C): [0, -1, 1, 0] (B-1, C+1)

**V3 (C-D):**
- HIGH (C > D): [0, 0, 1, -1] (C+1, D-1)
- EQUAL (C = D): [0, 0, 1, 0] (C+1)
- LOW (C < D): [0, 0, -1, 1] (C-1, D+1)

**Constraints:**
- Deltas must only modify tanks assigned to the valve.
- All changes apply simultaneously with max(0, value).

**Comparison Case Logic**
- V1 (A/B): Compare A vs B → HIGH if A > B, LOW if A < B.
- V2 (B/C): Compare B vs C → HIGH if B > C, LOW if B < C.
- V3 (C/D): Compare C vs D → HIGH if C > D, LOW if C < D.
- EQUAL case triggers delta only when values match exactly.

**Delta Application Constraints**
- Deltas must be consistent across all instances of the same valve-comparison pair.
- Example: If V2 LOW → [0, -1, 1, 0], this must be used every time B < C.
- Invalid deltas (e.g., V3 HIGH affecting A) must be rejected as they violate valve-specific assignments.

**State Transition Rules**
- After applying delta vector, clamp all tank levels to ≥0.
- Prior state must be preserved until all deltas are validated.
- Rejected deltas (e.g., V2 LOW → [0,0,0,0] in H03 step 4) must trigger immediate retry with correct rule table entry.
