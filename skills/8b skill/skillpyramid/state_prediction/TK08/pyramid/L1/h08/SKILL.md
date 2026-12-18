---
name: state-prediction-tk08-h08
description: |
  Applies valve delta vectors via reuse of standardized comparison-case rules
---

### Skill: Valve Delta Rules with Reuse of Comparison Case Vectors

**Purpose**
Applies standardized delta vectors to water tanks based on valve operations and comparison cases, delegating delta logic to a shared skill.

**When to Use**
- When a valve (V1/V2/V3) is opened with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.
- Delegates delta vector application to [reuse skill: valve-delta-vectors-for-comparison-cases | when: known valve-comparison pair | provides: standardized delta vectors]

**Inputs / Expected Context**
- Current water levels [A, B, C, D]
- Specified valve action (V1/V2/V3)
- Pre-action comparison case (LOW/EQUAL/HIGH) between connected tanks

**Workflow**
1. Identify the valve and comparison case from the input.
2. [reuse skill: valve-delta-vectors-for-comparison-cases | when: known valve-comparison pair | provides: standardized delta vectors]
3. Apply the delta vector to all four tanks simultaneously:  
   next_state[i] = max(0, before[i] + delta[i])
4. Clamp all values to ≥0.

**Verification**
- Confirm the resulting levels match expected outcomes for known cases (e.g., V1 LOW in H01, V2 HIGH in H04).

**Constraints / Guardrails**
- Only applies to specified comparison cases; untested cases (e.g., V2 LOW, V3 EQUAL/HIGH) are not supported.
- Delta vectors are applied to all four tanks, even those not directly connected to the valve.
- Clamps negative values to zero.
- Relies on [reuse skill: valve-delta-vectors-for-comparison-cases | when: known valve-comparison pair | provides: standardized delta vectors] for delta logic.

**Supported Rules**
- **V1 (A & B):**  
  - **LOW (A < B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 LOW | provides: [0, -1, 0, +1]]  
  - **EQUAL (A = B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 EQUAL | provides: [+1, -1, -1, 0]]  
  - **HIGH (A > B):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V1 HIGH | provides: [0, +1, 0, 0]]  

- **V2 (B & C):**  
  - **HIGH (B > C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH | provides: [-1, +1, -1, 0]]  
  - **EQUAL (B = C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 EQUAL | provides: [-1, -1, 0, 0]]  

- **V3 (C & D):**  
  - **LOW (C < D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: [-1, 0, -1, +1]]  
  - **EQUAL (C = D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 EQUAL | provides: [1, 0, 0, 0]]
