---
name: state-prediction-tk12-h12
description: |
  **Skill Output:**
---

**Skill Output:**

Based on trajectory H12, the rules for valve operations are as follows:  

1. **Valve V2**  
   - **Comparison HIGH (B > C):** Delta vector [1, -1, 0, -1] (steps 1–2).  
     - Example: Before [7,4,2,8] → After [8,3,2,7].  
   - **Comparison EQUAL (B = C):** Delta vector [0, 0, +1, 0] (step 3).  
     - Example: Before [9,2,2,6] → After [9,2,3,6].  
   - **Comparison LOW (B < C):** Delta vector [0, 0, +1, -1] (step 4).  
     - Example: Before [9,2,3,6] → After [9,2,4,5].  

2. **Valve V3**  
   - **Comparison LOW (C < D):** Delta vector [1, +1, -1, 0] (step 5).  
     - Example: Before [9,2,4,5] → After [10,3,3,5].  
   - **Untested Cases:** Rules for **HIGH (C > D)** and **EQUAL (C = D)** are not observed in the trajectory.  

**Unresolved Possibilities:**  
- For V3, the rules for HIGH and EQUAL comparisons remain unverified.  
- The delta for V2 in LOW cases is uniquely confirmed, but no other valve rules are fully tested.  

**Supported Rules:**  
- V2's deltas for HIGH, EQUAL, and LOW are validated by the trajectory.  
- V3's LOW case is confirmed, but other cases require further data.  

**Observations:**  
- The trajectory confirms that valve operations depend on the comparison between the two assigned tanks, with consistent delta vectors for each case.  
- All changes occur simultaneously, with tank levels clamped to zero if negative.  

This skill synthesizes the observed rules and identifies gaps in the evidence, ensuring adherence to the public feedback semantics.
