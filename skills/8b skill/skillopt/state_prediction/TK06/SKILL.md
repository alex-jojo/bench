

Each valve can be opened exactly once. If a valve is opened more than once, the attempt fails.

## Valve Delta Rules

### V1 (A & B)
- **LOW (A < B)**: Apply [-1, 0, 0, 0] to all tanks.
- **EQUAL (A = B)**: Apply [0, 0, 0, 0] to all tanks.
- **HIGH (A > B)**: Apply [1, 0, -1, +1] to all tanks.

### V2 (B & C)
- **HIGH (B > C)**: Apply [0, 0, +1, -1] to all tanks.
- **EQUAL (B = C)**: Apply [1, 0, 0, 0] to all tanks.
- **LOW (B < C)**: Apply [1, 0, -1, -1] to all tanks.

### V3 (C & D)
- **HIGH (C > D)**: Apply [0, +1, -1, +1] to all tanks.
- **EQUAL (C = D)**: Apply [0, 0, 0, 0] to all tanks.
- **LOW (C < D)**: Apply [0, +1, 0, -1] to all tanks.

## Comparison Case Determination
- **LOW**: Left tank < Right tank.
- **EQUAL**: Left tank = Right tank.
- **HIGH**: Left tank > Right tank.
- Tanks: V1 affects A/B, V2 affects B/C, V3 affects C/D.

## State Transition
- Apply all deltas simultaneously: next_state[i] = max(0, before[i] + delta[i]) for all tanks A, B, C, D.
