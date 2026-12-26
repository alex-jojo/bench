---
name: state-prediction-tk04-h20
description: |
  Skill: Valve Behavior Based on Comparison Cases
---

### Skill: Valve Behavior Based on Comparison Cases

**Observed Rules:**
1. **V2 (B-C):**  
   - **HIGH (B > C):** `[+1, -1, +1, 0]` (A↑, B↓, C↑, D unchanged).  
     *Evidence:* Trajectory H20 steps 1, 5.  
   - **LOW (B < C):** `[0, 0, 0, +1]` (D↑ only).  
     *Evidence:* Trajectory H20 steps 6–8.  
   - **EQUAL (B = C):** Unobserved; no rule established.  

2. **V1 (A-B):**  
   - **LOW (A < B):** `[0, +1, 0, 0]` (B↑ only).  
     *Evidence:* Trajectory H20 step 2.  
   - **HIGH (A > B) or EQUAL:** Unobserved; no rule established.  

3. **V3 (C-D):**  
   - **HIGH (C > D):** `[0, -1, 0, +1]` (B↓, D↑).  
     *Evidence:* Trajectory H20 steps 3–4.  
   - **LOW (C < D) or EQUAL:** Unobserved; no rule established.  

**Unresolved Cases:**  
- No evidence for EQUAL comparisons (e.g., V2 when B = C).  
- No evidence for HIGH comparisons (e.g., V1 when A > B).  

**Constraints:**  
- Changes are applied simultaneously; negative levels are clamped to 0.  
- Rules are provisional; single examples do not confirm universal behavior.  

**Trajectory IDs:** H20 (steps 1–8).
