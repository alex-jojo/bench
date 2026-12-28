---
name: state-prediction-tk03-h13
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory provides rules for valve operations based on comparison cases. Supported rules:  

- **V1 (A/B):**  
  - **EQUAL (A = B):** Δ = [1, -1, 0, 0] (A↑1, B↓1).  
  - **HIGH (A > B):** Δ = [1, 0, 0, 0] (A↑1, B unchanged).  

- **V2 (B/C):**  
  - **LOW (B < C):** Δ = [-1, -1, 1, 0] (B↓1, C↑1).  

- **V3 (C/D):**  
  - **EQUAL (C = D):** Δ = [-1, 0, -1, 0] (C↓1, A↓1).  
  - **LOW (C < D):** Δ = [-1, 1, 1, 0] (A↓1, B↑1, C↑1).  

**Unverified Cases:**  
- **V1 (LOW):** No data; rules for B < A are untested.  
- **V2 (HIGH):** No data; rules for C > B are untested.  
- **V3 (HIGH):** No data; rules for C > D are untested.  

**Evidence:**  
- Trajectory ID "H13" confirms rules for V1 (EQUAL/HIGH), V2 (LOW), and V3 (EQUAL/LOW).  
- All deltas are applied simultaneously, with tanks clamped to ≥0.  

**Unresolved:**  
- No evidence for rules outside observed comparison cases. Alternative explanations (e.g., V3 HIGH case) remain possible.
