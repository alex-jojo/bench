

**Valve Delta Rules**

Apply the following delta vectors based on the comparison case of the valve's assigned tanks (re-evaluated for each action). All changes happen simultaneously, with negative values clamped to 0:

**V1 (A vs B):**
- HIGH (A > B): `[-1, 0, +1, -1]`
- EQUAL (A = B): `[-1, 0, 0, 0]`
- LOW (A < B): `[-1, 0, +1, 0]`

**V2 (B vs C):**
- HIGH (B > C): `[+1, -1, 0, -1]`
- EQUAL (B = C): `[0, 0, 0, 0]`
- LOW (B < C): `[0, 0, +1, -1]`

**V3 (C vs D):**
- HIGH (C > D): `[0, +1, -1, 0]`
- EQUAL (C = D): `[0, 0, +1, 0]`
- LOW (C < D): `[0, -1, 0, +1]`

**Clamping Rule:** `next[i] = max(0, before[i] + delta[i])`

**Execution Protocol**

1. For the specified valve, compare its assigned tanks using the original before state:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Determine comparison_case (HIGH, EQUAL, LOW) based on the comparison.
3. Apply the corresponding delta vector from the Valve Delta Rules table.
4. Clamp negative values to 0 in the resulting state.
