

## Valve Comparison Rules
- V1 compares A vs B (before[0] vs before[1])
- V2 compares B vs C (before[1] vs before[2])
- V3 compares C vs D (before[2] vs before[3])

## Delta Application Rules
- Apply delta vector to all four tanks: next_state[i] = max(0, before[i] + delta[i])
- Delta vectors are valve-specific and comparison-case-specific

## Valve Delta Rules

### V1 (A-B)
- HIGH (A > B): [1, -1, 0, 0]
- EQUAL (A = B): [0, 1, 0, 0]
- LOW (A < B): [0, -1, 0, 1]

### V2 (B-C)
- HIGH (B > C): [0, -1, 0, 0]
- EQUAL (B = C): [0, -1, 0, 1]
- LOW (B < C): [0, 0, 0, 1]

### V3 (C-D)
- HIGH (C > D): [0, 0, -1, 1]
- EQUAL (C = D): [1, 1, 0, -1]
- LOW (C < D): [0, 0, 1, -1]

## State Transition Constraints
1. Apply deltas simultaneously to all four tanks
2. Set levels to 0 if negative: next_state[i] = max(0, before[i] + delta[i])
3. Only open specified valve once per action

## Budget Constraint
- Maximum 4 steps allowed (H11) or 5 steps (H12). Exceeding steps results in reward 0.
