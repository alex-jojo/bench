

### Skill for Predicting Water Level Changes Based on Valve Actions

**Rules for Each Valve:**

1. **Valve V1 (A and B):**  
   - **Always:**  
     - Tank A decreases by 1.  
     - Tank B remains unchanged.  
   - **Applicability:** Applies regardless of the comparison between A and B.  
   - **Example:**  
     - Before: [5,7,7,4] → After: [4,7,7,4] (A decreases by 1, B stays same).  

2. **Valve V2 (B and C):**  
   - **If B > C (HIGH):**  
     - Tank B decreases by 1.  
     - Tank C remains unchanged.  
   - **If B < C (LOW):**  
     - Tank C increases by 1.  
     - Tank B remains unchanged.  
   - **If B == C (EQUAL):**  
     - Tank B decreases by 1.  
     - Tank C increases by 1.  
   - **Applicability:** Based on the comparison between B and C.  
   - **Example:**  
     - Before: [7,8,5,9] (B=8 > C=5) → After: [8,7,5,9] (B decreases by 1).  

3. **Valve V3 (C and D):**  
   - **If C > D (HIGH):**  
     - Tank C decreases by 1.  
     - Tank D remains unchanged.  
   - **If C == D (EQUAL):**  
     - Tank C increases by 1.  
     - Tank D remains unchanged.  
   - **If C < D (LOW):**  
     - Tank C decreases by 1.  
     - Tank D remains unchanged.  
   - **Applicability:** Based on the comparison between C and D.  
   - **Example:**  
     - Before: [8,6,6,6] (C=6 == D=6) → After: [8,6,7,6] (C increases by 1).  

**Unresolved Cases:**  
- **Valve V2 (EQUAL):** No explicit examples in the provided trajectories confirm the rule for equal comparison. However, the pattern of "B decreases by 1, C increases by 1" is inferred from the lack of contradictory evidence.  
- **Valve V1 (EQUAL/LOW/HIGH):** The rule applies uniformly (A decreases by 1, B unchanged), regardless of comparison.  

**Citations:**  
- **H01, H02, H05, H06:** Validate V1's rule.  
- **H02, H07, H08:** Validate V2's rules for HIGH and LOW.  
- **H02, H04, H03:** Validate V3's rules for HIGH, EQUAL, and LOW.  

**Note:** Trajectories with inconsistent data (e.g., H03's step 1) may require re-evaluation, but the rules above align with the majority of observed cases.