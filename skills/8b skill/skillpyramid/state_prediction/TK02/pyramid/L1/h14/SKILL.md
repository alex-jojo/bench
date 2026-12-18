---
name: state-prediction-tk02-h14
description: |
  Skill: Valve Rule Inference for Tank Level Adjustments with Delta Reuse
---

### Skill: Valve Rule Inference for Tank Level Adjustments

**Supported Rules:**
- **Valve V1 (A-B):**
  - **EQUAL (A == B):** Δ = [1, 0, 0, -1]  
    *Example:* Step 1 (A=3, B=3 → A+1, D-1).
  - **HIGH (A > B):** Δ = [-1, 0, -1, +1]  
    *Example:* Step 2 (A=4, B=3 → A-1, C-1, D+1).
  - **LOW (A < B):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: delta for V1 LOW]  
    *Example:* Step 4 (A=2, B=3 → A+1).

- **Valve V2 (B-C):**
  - **HIGH (B > C):** Δ = [-1, 0, 0, 0]  
    *Example:* Steps 6-7 (B=3, C=1 → A-1).
  - **LOW (B < C):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: delta for V2 LOW]  
    *Example:* Step 5 (B=2, C=3 → B+1, C-1, D+1).

- **Valve V3 (C-D):**
  - **LOW (C < D):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: delta for V3 LOW]  
    *Example:* Step 3 (C=2, D=4 → C-1, D-1).

**Unresolved Cases:**
- **V2 (B-C):** No data for **EQUAL (B == C)** or **LOW (B < C)**.
- **V3 (C-D):** No data for **HIGH (C > D)** or **EQUAL (C == D)**.

**Observations:**
- The trajectory shows consistent delta vectors for tested cases, but untested scenarios (e.g., V2 with EQUAL/LOW) remain unresolved.  
- The final reward of 0 indicates the goal [2,3,0,4] was not achieved, but this does not invalidate the derived rules for the observed steps.  

**Caveats:**
- Rules apply only to the tested comparison cases. Unobserved cases may behave differently.  
- Changes to non-connected tanks (e.g., V1 affecting D) are explicitly modeled via delta vectors, even though the valve’s physical connection suggests otherwise. This implies the system’s behavior may include indirect tank interactions.
