---
name: state-prediction-tk11-h03
description: |
  **Skill Output:**
---

**Skill Output:**  
Based on the trajectory H03, the following rules are supported:  

1. **Valve V1 (A/B):**  
   - **Comparison_case = LOW (A < B):** Delta vector `[+1, -1, 0, +1]`.  
     - Example: Before `[3,5,4,0]` → After `[4,4,4,1]`.  
   - **Comparison_case = EQUAL (A = B):** Delta vector `[-1, +1, 0, 0]`.  
     - Example: Before `[4,4,4,1]` → After `[3,5,4,1]`.  

2. **Valve V2 (B/C):**  
   - **Comparison_case = HIGH (B > C):** Delta vector `[0, 0, 0, -1]`.  
     - Example: Before `[3,5,4,2]` → After `[3,5,4,1]`.  

**Unresolved Cases:**  
- **Valve V1** in **HIGH (A > B)** or **LOW (A < B)** for other scenarios (no data).  
- **Valve V2** in **EQUAL (B = C)** or **LOW (B < C)** (no data).  
- **Valve V3 (C/D)** (no steps in the trajectory).  

**Evidence Rules Out:**  
- For V2, **HIGH (B > C)** consistently leads to `D -= 1`, not other changes.  
- For V1, **EQUAL (A = B)** consistently leads to `A -= 1, B += 1`, not other deltas.  

**Untested Possibilities:**  
- Other comparison cases for V1/V2 (e.g., V1 HIGH, V2 EQUAL).  
- Behavior of V3 (no data).  

This skill is derived from the observed trajectory, with rules validated for tested cases and unresolved cases marked as untested.
