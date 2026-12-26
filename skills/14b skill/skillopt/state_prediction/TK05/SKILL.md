

## Valve Rules

### V1
- **HIGH (A > B):** [-1, 0, 0, 0]
- **EQUAL (A = B):** [-1, 0, 0, 0]
- **LOW (A < B):** [0, -1, 0, 0]

### V2
- **HIGH (B > C):** [0, 0, +1, 0]
- **EQUAL (B = C):** [0, 0, +1, 0]
- **LOW (B < C):** [0, +1, 0, 0]

### V3
- **HIGH (C > D):** [0, -1, 0, -1]
- **EQUAL (C = D):** [0, 0, 0, +1]
- **LOW (C < D):** [0, -1, +1, +1]

**State Transition Protocol**

1. For the specified valve, compare its assigned tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Determine case: HIGH (left > right), EQUAL, LOW (left < right)
3. Apply the corresponding delta vector from Valve Rules
4. Clamp all resulting values to ≥0 using `max(0, before[i] + delta[i])`

Example: V1 HIGH (A=5, B=2) → [-1,0,0,0] → [4,2,10,3]
