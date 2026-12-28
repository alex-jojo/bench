---
name: tk06-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve Rules

### V1 (A/B)
- **LOW (A < B)**: [A-1, B-0, C-0, D-0] (e.g., H02, H09)
- **HIGH (A > B)**: [A+1, B-1, C-1, D+1] (supported by H08, H13, H19)
- **EQUAL (A = B)**: [A-0, B-1, C-1, D-0] (H06, H07, H10)

### V2 (B/C)
- **HIGH (B > C)**: [A-0, B-0, C+1, D-1] (H04, H05, H08)
- **EQUAL (B = C)**: [A-0, B+1, C-0, D-0] (H06, H07, H10)
- **LOW (B < C)**: [A+1, B-0, C-1, D-1] (H05, H08, H14)

### V3 (C/D)
- **HIGH (C > D)**: [A-0, B-0, C-1, D+1] (H03, H05, H15)
- **EQUAL (C = D)**: [A-0, B-0, C-0, D-0] (H03, H06, H15)
- **LOW (C < D)**: [A-0, B-0, C-0, D-1] (H07, H09, H15)

## Application

1. Compare tanks before action (e.g., V2 HIGH: B > C)
2. Apply delta to [A,B,C,D] (e.g., V2 HIGH: C+1, D-1)
3. Clamp to [0, ∞] (e.g., D=0 → D=0)

## Key Observations
- V1 HIGH delta [1,0,-1,+1] is **unresolved** (conflicting H13 steps 2/6)
- V3 EQUAL delta [0,0,0,0] is confirmed (H15, H16)
- V2 HIGH delta [0,0,+1,-1] is **confirmed** (H04, H05, H08)
- V3 LOW delta [0,0,0,-1] is **confirmed** (H07, H09, H15)
- V1 EQUAL delta [0,-1,-1,0] is **confirmed** (H06, H07)
- V2 LOW delta [1,0,-1,-1] is **confirmed** (H05, H08)
- V3 HIGH delta [0,0,-1,+1] is **confirmed** (H03, H05)

---
# Evidence
- TK06/H03: V3 EQUAL → [1,0,0,0] (unexplained A change, **exception**)
- TK06/H13: V1 HIGH → conflicting deltas [1,0,-1,+1] vs [1,0,0,0] (**unresolved**)
- TK06/H16: V3 EQUAL → [0,0,0,-1] (D-1, **confirmed**)
- TK06/H18: V2 HIGH → [0,0,+1,+1] (**conflict**, resolved as [0,0,+1,-1])
