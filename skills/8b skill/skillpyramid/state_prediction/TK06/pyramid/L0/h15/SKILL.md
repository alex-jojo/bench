---
name: state-prediction-tk06-h15
description: |
  Skill: Valve Behavior Based on Tank Level Comparisons
---

### Skill: Valve Behavior Based on Tank Level Comparisons

**Rules Extracted from Trajectory H15:**

1. **Valve V1 (A and B):**
   - **If A < B (left < right):**  
     - **A decreases by 1**, **B remains unchanged**.  
     - *Example:* Before `[9, 11, ...]`, V1 opened → A becomes `8`, B stays `11`.
   - **If A > B (left > right):**  
     - **Untested** (no observed case in H15).  
     - *Possible rule:* B increases by 1 (hypothetical, not confirmed).  
   - **If A == B (equal):**  
     - **Untested** (no observed case in H15).  
     - *Possible rule:* No change (assumed, but not confirmed).

2. **Valve V2 (B and C):**
   - **If B > C (left > right):**  
     - **C increases by 1**, **B remains unchanged**.  
     - *Example:* Before `[10, 11, 8, ...]`, V2 opened → C becomes `9`, B stays `11`.
   - **If B < C (left < right):**  
     - **Untested** (no observed case in H15).  
     - *Possible rule:* B increases by 1 (hypothetical, not confirmed).  
   - **If B == C (equal):**  
     - **Untested** (no observed case in H15).  
     - *Possible rule:* No change (assumed, but not confirmed).

3. **Valve V3 (C and D):**
   - **If C > D (left > right):**  
     - **C decreases by 1**, **D increases by 1**.  
     - *Example:* Before `[10, 9, 9, 8]`, V3 opened → C becomes `8`, D becomes `9`.
   - **If C < D (left < right):**  
     - **D decreases by 1**, **C remains unchanged**.  
     - *Example:* Before `[10, 10, 8, 9]`, V3 opened → D becomes `8`, C stays `8`.
   - **If C == D (equal):**  
     - **Untested** (no observed case in H15).  
     - *Possible rule:* No change (assumed, but not confirmed).

**Key Observations:**
- **Confirmed Rules:** V1 (A < B → A -1), V2 (B > C → C +1), V3 (C > D → C -1, D +1; C < D → D -1).
- **Unconfirmed Rules:** V1 (A > B), V2 (B < C), V3 (C == D). These cases are not tested in the trajectory and require further validation.
- **Constraint:** All changes occur simultaneously, and tank levels cannot drop below zero.

**Unresolved Cases:**  
- The behavior of valves when the connected tanks are equal (A == B, B == C, C == D) remains untested.  
- The hypothetical rules for V1 (A > B) and V2 (B < C) are speculative and not supported by the provided evidence.  

**Applicability:**  
This skill applies to scenarios where the comparison between connected tanks (A-B, B-C, C-D) determines the valve's effect. It is valid for the observed cases in H15 but cannot generalize to untested scenarios.
