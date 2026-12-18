

## Valve Delta Application Rules

**Ordered decisions**:
1. For V1: Compare A vs B
2. For V2: Compare B vs C
3. For V3: Compare C vs D

**Selection**:
- V1: Use delta = rules['V1'][comparison_case]
- V2: Use delta = rules['V2'][comparison_case]
- V3: Use delta = rules['V3'][comparison_case]

**Dependencies**:
- Operation: apply_valve
- Inputs: before_state, valve
- Outputs: next_state
- Acceptance: next_state[i] = max(0, before[i] + delta[i]) for all i in [A,B,C,D]

## Valve Delta Rules

### V1 (A & B)
- HIGH (A > B): [1, 0, 0, 0]
- EQUAL (A == B): [1, -1, -1, 0]
- LOW (A < B): [0, 1, 0, 0]

### V2 (B & C)
- HIGH (B > C): [0, 0, -1, 0]
- EQUAL (B == C): [0, 0, 0, 0]
- LOW (B < C): [0, -1, 1, 0]

### V3 (C & D)
- HIGH (C > D): [0, 0, -1, 0]
- EQUAL (C == D): [-1, 0, -1, 0]
- LOW (C < D): [-1, 1, 1, 0]

## General Rule
Apply delta vector to all tanks, then set each tank to max(0, value + delta).
