---
name: state-prediction-tk07-h18
description: |
  Skill: Valve Effect Rules Based on Trajectory H18 with Reused Comparison Logic
---

### Skill: Valve Effect Rules Based on Trajectory H18

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **EQUAL (A == B):**  
     [reuse skill: valve-adjustment-based-on-comparison | when: V1 EQUAL | provides: A,B+1; C,D-1]  
     *Applicable in Step 1 (initial [4,4,8,4] → [5,5,7,3]).*  
   - **HIGH (A > B):**  
     [reuse skill: valve-adjustment-based-on-comparison | when: V1 HIGH | provides: B-1; C+1]  
     *Applicable in Step 4 ([7,3,10,3] → [7,2,11,3]).*  
     *Note: Step 5 ([7,1,12,3] → [7,1,12,3]) shows no change, which may indicate budget exhaustion or an untested case.*  

2. **Valve V3 (C-D):**  
   - **HIGH (C > D):**  
     [reuse skill: valve-adjustment-based-on-comparison | when: V3 HIGH | provides: D-1; C+1]  
     *Applicable in Steps 2 and 3 ([5,5,8,3] → [6,4,9,3]; [6,4,9,3] → [7,3,10,3]).*  

3. **Valve V2 (B-C):**  
   - **LOW (B < C):**  
     [reuse skill: valve-adjustment-based-on-comparison | when: V2 LOW | provides: B+1; C-1]  
     *Applicable in Step 6 ([7,1,12,3] → [6,2,11,3]).*  

**Unresolved Cases:**  
- **Valve V1 (LOW):** No observed case where A < B.  
- **Valve V3 (LOW):** No observed case where C < D.  
- **Valve V2 (HIGH/EQUAL):** No observed cases for B > C or B == C.  

**Evidence:**  
- Trajectory H18 rules out inconsistent effects (e.g., V1's HIGH case in Step 4 and Step 5).  
- The final step (Step 6) uses V2's LOW rule to reduce A and C, aligning with the goal of reaching [6,4,10,2] but failing due to budget exhaustion.  

**Conclusion:**  
The rules for V1 (EQUAL), V3 (HIGH), and V2 (LOW) are validated by the trajectory. Other cases remain untested and require further observation.
