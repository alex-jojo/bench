---
name: state-prediction-tk02-h05
description: |
  Skill: Valve Delta Rules for Comparison Cases with Reuse
---

### Skill: Valve Delta Rules for Comparison Cases with Reuse

**Supported Rules:**
1. **Valve V2 (B and C):**
   - **HIGH (B > C):** Delta = [-1, 0, 0, 0]  
     *Example:* Trajectory H05, Step 1: B=10 > C=7 → A decreases by 1, others unchanged.

2. **Valve V3 (C and D):**
   - **EQUAL (C = D):** Delta = [-1, -1, +1, 0]  
     *Example:* Trajectory H05, Step 2: C=7 = D=7 → A and B decrease by 1, C increases by 1.
   - **HIGH (C > D):** Delta = [0, 0, +1, 0]  
     *Example:* Trajectory H05, Steps 3–4: C=8 > D=7 → C increases by 1, others unchanged.

**Workflow**  
1. For **V1 LOW (A < B)**, **V2 LOW (B < C)**, and **V3 LOW (C < D)** cases:  
   [reuse skill: valve-low-delta-v1-v2-v3 | when: LOW comparison | provides: standardized delta vectors]  
2. For other cases, apply specific deltas as defined in supported rules.  
3. Clamp all values to ≥0 after applying deltas.

**Verification**  
- Confirm deltas match observed examples in trajectory data  
- Ensure all four tanks receive the full delta vector simultaneously  

**Constraints / Guardrails**  
- Only valid for specified comparison cases  
- Deltas for LOW cases are delegated to the shared skill  
- Non-connected tanks receive full delta vector  

**Output**  
- Updated tank levels [A, B, C, D] after applying valve-specific deltas
