---
name: valve-delta-rules
description: |
  Defines standardized delta vectors for predicting tank level changes after valve operations based on comparison cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Purpose**  
Provides standardized delta vectors for predicting tank level changes after opening valves V1, V2, or V3, based on comparison cases between connected tanks.

**When to Use**  
- When applying fixed delta vectors for valve operations  
- When comparison cases (HIGH, LOW, EQUAL) between connected tanks are known  

**Inputs / Expected Context**  
- Valve identifier (V1, V2, or V3)  
- Comparison case between connected tanks (HIGH, LOW, EQUAL)  

**Workflow**  
1. **Identify Valve and Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
2. **Retrieve Delta Vector**:  
   - Use the following rules:  
     - **Valve V1 (A-B):**  
       - HIGH (A > B): `[0, +1, 0, 0]` (B↑1)  
       - LOW (A < B): `[1, -1, 0, 1]` (A↑1, B↓1, D↑1)  
       - EQUAL (A == B): `[-1, +1, 0, 0]` (A↓1, B↑1)  
     - **Valve V2 (B-C):**  
       - HIGH (B > C): `[0, 0, 0, -1]` (D↓1)  
       - LOW (B < C): `[0, -1, 0, +1]` (B↓1, D↑1)  
       - EQUAL (B == C): `[+1, -1, 0, +1]` (A↑1, B↓1, D↑1)  
     - **Valve V3 (C-D):**  
       - HIGH (C > D): `[0, -1, -1, 0]` (B↓1, C↓1)  
       - LOW (C < D): `[0, +1, 0, 0]` (B↑1)  
       - EQUAL (C == D): `[0, -1, +1, -1]` (B↓1, C↑1, D↓1)  
3. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `next_state[i] = max(0, before[i] + delta[i])`  
4. **Clamp Negative Values**:  
   - Ensure no tank level falls below zero.  

**Verification**  
- Confirm delta vector matches valve and comparison case  
- Ensure all four tanks are updated with the delta  
- Verify negative levels are clamped to zero  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged  
- Deltas are fixed per valve/comparison case  
- Clamping to zero is enforced for negative values  

**Output**  
New water levels [A', B', C', D'] after applying the valve's delta vector

[reuse skill: valve-delta-rules | when: valve operation delta calculation | provides: standardized delta application logic]
