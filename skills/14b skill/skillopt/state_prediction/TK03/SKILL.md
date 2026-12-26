

**Valve Delta Constraints**
- V1 (A-B): Only A/B may change (C/D deltas must be 0)
- V2 (B-C): Only B/C may change (A/D deltas must be 0)
- V3 (C-D): Only C/D may change (A/B deltas must be 0)

**Delta Vectors**
- V1:
  - HIGH: [1, -1, 0, 0]
  - EQUAL: [1, -1, 0, 0]
  - LOW: [-1, 1, 0, 0]
- V2:
  - HIGH: [0, 1, -1, 0]
  - EQUAL: [0, 1, -1, 0]
  - LOW: [0, -1, 1, 0]
- V3:
  - HIGH: [0, 0, 1, -1]
  - EQUAL: [0, 0, -1, 0]
  - LOW: [0, 0, -1, 1]

**Procedure**
1. Determine comparison case from assigned tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Apply corresponding delta vector
3. Clamp all tanks: next_state[i] = max(0, before[i] + delta[i])

**General Process**
1. Identify the valve and its assigned tanks.
2. Compare the assigned tanks (e.g., B vs C for V2) to determine HIGH/EQUAL/LOW.
3. Use the valve's rule table to select the delta vector.
4. Apply the delta to all four tanks simultaneously.
5. Clamp any negative values to 0.
