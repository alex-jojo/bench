

### Delta Vector Rules
- **V1 (A/B):**
  - HIGH (A > B): [-1, +1, 0, 0]
  - LOW (A < B): [+1, -1, 0, 0]
  - EQUAL: [0, 0, 0, 0]
- **V2 (B/C):**
  - HIGH (B > C): [0, +1, -1, 0]
  - LOW (B < C): [0, 0, +1, -1]
  - EQUAL: [0, 0, 0, 0]
- **V3 (C/D):**
  - HIGH (C > D): [0, 0, -1, 0]
  - LOW (C < D): [0, 0, +1, -1]
  - EQUAL: [0, 0, +1, 0]

### Valve Operation Constraints
- Only the specified valve opens once per step
- Delta vectors apply to all four tanks simultaneously
- Post-operation values clamped to [0, ∞)
- Comparison cases determined from original before state
