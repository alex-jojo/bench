---
name: valve-delta-vectors-for-comparison-cases
description: |
  Applies standardized delta vectors to tanks based on valve and comparison case
---

### Skill: Valve Delta Vectors for Comparison Cases

**Supported Rules**
- **V1 (A & B):**
  - **LOW (A < B):** Δ = [0, -1, 0, +1]  
    *Example:* [5,9,2,8] → [5,8,2,9]
  - **EQUAL (A = B):** Δ = [+1, -1, -1, 0]  
    *Example:* [6,6,2,6] → [7,5,1,6]
  - **HIGH (A > B):** Δ = [0, +1, 0, 0]  
    *Example:* [7,4,3,6] → [7,5,3,6]

- **V2 (B & C):**
  - **HIGH (B > C):** Δ = [-1, +1, -1, 0]  
    *Example:* [5,8,2,9] → [4,9,1,9]
  - **EQUAL (B = C):** Δ = [-1, -1, 0, 0]  
    *Example:* [4,6,6,2] → [3,5,6,2]

- **V3 (C & D):**
  - **LOW (C < D):** Δ = [-1, 0, -1, +1]  
    *Example:* [4,8,1,10] → [3,8,0,11]
  - **EQUAL (C = D):** Δ = [1, 0, 0, 0]  
    *Example:* [8,4,4,5] → [9,4,4,5]
  - **HIGH (C > D):** Δ = [-1, 0, 0, -1]  
    *Example:* [6,4,5,3] → [5,4,5,2]

**When to Use**
- When a valve (V1/V2/V3) is opened with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.

**Inputs / Expected Context**
- Current water levels [A, B, C, D]
- Specified valve action (V1/V2/V3)
- Pre-action comparison case (LOW/EQUAL/HIGH) between connected tanks

**Workflow**
1. Identify the valve and comparison case from the input.
2. Retrieve the corresponding delta vector from the rules.
3. Apply the delta vector to all four tanks simultaneously:  
   next_state[i] = max(0, before[i] + delta[i])
4. Clamp all values to ≥0.

**Verification**
- Confirm the resulting levels match expected outcomes for known cases (e.g., V1 LOW in H01, V2 HIGH in H04).

**Constraints / Guardrails**
- Only applies to specified comparison cases; untested cases (e.g., V2 LOW, V3 EQUAL/HIGH) are not supported.
- Delta vectors are applied to all four tanks, even those not directly connected to the valve.
- Clamps negative values to zero.

**Output**
- Updated water levels [A, B, C, D] after applying the valve's delta vector.

[reuse skill: valve-delta-vectors-for-comparison-cases | when: valve operation | provides: standardized delta vectors]
