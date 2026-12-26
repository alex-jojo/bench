---
name: state-prediction-tk03-h12
description: |
  **Skill: Valve Action Effects from Trajectory H12**
---

**Skill: Valve Action Effects from Trajectory H12**  

**Observed Rules:**  
- **V1 (A-B):**  
  - **EQUAL (A=B):** `[+1, -1, -1, 0]` (Step 1: A=3→4, B=3→2, C=8→7).  
  - **HIGH (A>B):** `[+1, 0, 0, 0]` (Step 2: A=4→5, B=2→2).  

- **V3 (C-D):**  
  - **HIGH (C>D):** `[0, 0, -1, 0]` (Steps 3-4: C=7→6→5).  

- **V2 (B-C):**  
  - **LOW (B<C):** `[-1, -1, +1, 0]` (Step 5: B=2→1, C=5→6).  

**Applicability:**  
These rules apply to the specific comparison cases observed in H12. For example, V1’s `[+1, -1, -1, 0]` change occurs only when A and B are equal.  

**Unresolved Cases:**  
- V1’s behavior when A < B (LOW case) is untested.  
- V2’s effects for HIGH (B>C) or EQUAL (B=C) are untested.  
- V3’s effects for LOW (C<D) or EQUAL (C=D) are untested.  

**Evidence:**  
Trajectory H12 confirms these rules but does not rule out alternative behaviors for untested cases.
