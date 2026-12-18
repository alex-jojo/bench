---
name: state-prediction-tk08-h06
description: |
  Skill: Valve Rule Inference from Trajectory H06 with shared delta vectors
---

### Skill: Valve Rule Inference from Trajectory H06

**Supported Rules:**
1. **Valve V2 (B & C):**  
   - **Comparison: HIGH (B > C)** → [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH | provides: [-1, +1, -1, 0]]  
     *Applies to all four tanks simultaneously.*  
     *Example:* Steps 2–5 show this rule in action, reducing A by 1, increasing B by 1, reducing C by 1, and leaving D unchanged.  

2. **Valve V3 (C & D):**  
   - **Comparison: EQUAL (C = D)** → [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 EQUAL | provides: [1, 0, 0, 0]]  
     *Applies to all four tanks simultaneously.*  
     *Example:* Step 1 shows this rule, increasing A by 1 while leaving B, C, and D unchanged.  

**Unresolved Cases:**  
- **Valve V1 (A & B):** Rules for HIGH, EQUAL, and LOW comparisons are not tested in this trajectory.  
- **Valve V2 (B & C):** Rules for EQUAL and LOW comparisons are untested.  
- **Valve V3 (C & D):** Rules for HIGH and LOW comparisons are untested.  

**Observations:**  
- The delta vectors are applied to **all four tanks** regardless of the valve's connected tanks, which may imply an abstract rule mapping comparisons to global adjustments.  
- The trajectory confirms that **V2's HIGH rule** is consistent across multiple steps, while **V3's EQUAL rule** is validated once.  
- No evidence rules out alternative delta vectors for untested cases.  

**Caveats:**  
- A single example (e.g., V3's EQUAL rule) cannot establish a universal rule for all EQUAL comparisons.  
- The delta vector for V3 in EQUAL case increases A, which is unrelated to its connected tanks (C and D), suggesting the rules are not directly tied to physical connections.
