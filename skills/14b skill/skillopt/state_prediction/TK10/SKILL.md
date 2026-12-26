

## Valve Delta Rules

### V1
- **LOW (A < B):** [0, -1, 0, 0] (only affects B)
- **EQUAL (A == B):** [0, +1, 0, 0] (only affects B)

### V2
- **HIGH (B > C):** [0, -1, 0, 0] (only affects B)
- **EQUAL (B == C):** [0, -1, 0, 0] (only affects B)

### V3
- **HIGH (C > D):** [0, 0, -1, 0] (only affects C)
- **LOW (C < D):** [0, 0, 0, -1] (only affects D)

**Valve Delta Scope Rule**: Delta vectors must only affect assigned tanks. V1: [A,B]; V2: [B,C]; V3: [C,D]. No other tanks may change.

**State Transition Rule**: After applying delta, set any negative tank level to zero. This must happen simultaneously for all tanks, not sequentially.

**Comparison Case Determination**: Before applying a valve, compare assigned tanks (V1: A vs B; V2: B vs C; V3: C vs D) to determine HIGH/EQUAL/LOW. This must be done using the original before state, not intermediate steps.
