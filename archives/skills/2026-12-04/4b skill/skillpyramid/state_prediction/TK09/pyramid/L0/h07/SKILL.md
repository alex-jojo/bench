---
name: state-prediction-tk09-h07
description: |
  **Skill Output:**
---

**Skill Output:**

Based on the trajectory, the following rules are supported:

1. **V3 (C/D):**  
   - **EQUAL** (C = D):  
     - ΔA = -1, ΔB = -1, ΔC = +1, ΔD = 0.  
     *Example:* When C and D are equal, both A and B decrease by 1, while C increases by 1, and D remains unchanged.

2. **V2 (B/C):**  
   - **LOW** (B < C):  
     - ΔA = 0, ΔB = 0, ΔC = 0, ΔD = +1.  
     *Example:* When B < C, D increases by 1, while A, B, and C remain unchanged.

3. **V1 (A/B):**  
   - **EQUAL** (A = B):  
     - ΔA = 0, ΔB = 0, ΔC = -1, ΔD = 0.  
     *Example:* When A = B, C decreases by 1, while A, B, and D remain unchanged.

**Unverified Cases:**  
- **V2 (B/C):**  
  - **HIGH** (B > C) or **EQUAL** (B = C) are untested.  
  - **V3 (C/D):**  
  - **HIGH** (C > D) or **LOW** (C < D) are untested.  
  - **V1 (A/B):**  
  - **HIGH** (A > B) or **LOW** (A < B) are untested.  

**Notes:**  
- The trajectory confirms the rules for **EQUAL** comparisons in V3, **LOW** in V2, and **EQUAL** in V1.  
- Other comparison cases (HIGH, LOW, EQUAL for other valves) are not observed in the provided data.  
- The skill assumes fixed changes per comparison for each valve, as per the problem's constraints.
