---
name: valve-comparison-adjustment
description: |
  Applies deterministic tank level changes based on resolved valve comparisons (HIGH, EQUAL, LOW) for V1 (A-B), V2 (B-C), and V3 (C-D)
---

### Skill: Valve Comparison Adjustment

**Purpose**  
Determines tank level changes for resolved comparison states (HIGH, EQUAL, LOW) for valves V1 (A-B), V2 (B-C), and V3 (C-D).  

**When to Use**  
- When a valve is opened exactly once, with changes applied simultaneously to all four tanks.  
- When the comparison between connected tanks is known (HIGH, EQUAL, LOW) and falls within resolved cases.  

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Valve action (V1, V2, V3)  
- Pre-action comparison result (HIGH, EQUAL, LOW)  

**Workflow**  
1. **Valve V1 (A-B):**  
   - **HIGH (A > B):** A increases by 1, B remains unchanged.  
   - **EQUAL (A = B):** A decreases by 1, B increases by 1.  
   - **LOW (A < B):** A increases by 1, B decreases by 1.  

2. **Valve V2 (B-C):**  
   - **LOW (B < C):** B decreases by 1, C increases by 1.  
   - **EQUAL (B = C):** B decreases by 1, C decreases by 1.  
   - **HIGH (B > C):** B increases by 1, C remains unchanged.  

3. **Valve V3 (C-D):**  
   - **EQUAL (C = D):** C decreases by 1, D increases by 1.  
   - **LOW (C < D):** C increases by 1, D remains unchanged.  
   - **HIGH (C > D):** C decreases by 1, D increases by 1.  

**Verification**  
- Confirm changes are applied simultaneously to all tanks.  
- Clamp negative levels to zero (e.g., if A=0 and V1 is HIGH, A becomes 1).  

**Constraints / Guardrails**  
- Only applies to resolved comparison cases (HIGH/LOW/EQUAL with observed patterns).  
- Unresolved cases (e.g., V1 LOW, V2 HIGH, V3 HIGH) are not supported.  
- Assumes the specified valve is the only one opened.  

**Output**  
- Updated tank levels [A, B, C, D] after applying the valve's deterministic adjustments.
