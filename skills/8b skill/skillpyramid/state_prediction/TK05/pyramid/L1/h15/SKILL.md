---
name: state-prediction-tk05-h15
description: |
  Skill: Valve Effect Rules Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Effect Rules Based on Tank Comparisons

#### **Supported Rules**  
1. **Valve V1 (A and B):**  
   - **HIGH (A > B):** A decreases by 1, B increases by 1.  
   - *Unresolved:* No data for EQUAL (A = B) or LOW (A < B).  

2. **Valve V2 (B and C):**  
   - **Always:** C increases by 1, B remains unchanged.  
   - *Unresolved:* No data for EQUAL (B = C) or HIGH (B > C).  

3. **Valve V3 (C and D):**  
   - **LOW (C < D):** C and D both increase by 1.  
   - *Unresolved:* No data for EQUAL (C = D) or HIGH (C > D).  

#### **Applicability**  
- Rules are derived from trajectory **H15**, where all observed valve openings align with the above patterns.  
- **V2** and **V3** show consistent behavior regardless of the comparison type, while **V1** only has data for HIGH comparisons.  

#### **Unresolved Cases**  
- **V1:** Behavior for EQUAL or LOW comparisons is untested.  
- **V2:** Behavior for EQUAL or HIGH comparisons is untested.  
- **V3:** Behavior for EQUAL or HIGH comparisons is untested.  

#### **Evidence**  
- **H15 Step 1 (V1):** A=12 > B=8 → A-1, B+1.  
- **H15 Step 2 (V2):** B=9 > C=7 → C+1, B same.  
- **H15 Step 3 (V3):** C=8 < D=10 → C+1, D+1.  
- **H15 Step 8 (V3):** C=12 < D=14 → C+1, D+1.  

#### **Limitations**  
- Rules apply only to observed cases. Untested scenarios (e.g., EQUAL or HIGH for V1/V3) may yield different outcomes.  
- No data exists for cases where tanks are equal, so these remain hypotheses.

#### **Workflow**  
1. **Determine Comparison**: Compare the two tanks connected by the valve (e.g., A and B for V1).  
   - Use [reuse skill: tank-comparison-adjustment | when: comparison result | provides: level adjustment] to calculate the adjustment.  
2. **Apply Valve-Specific Rules**:  
   - For **V1**: If HIGH, trigger A-1 and B+1.  
   - For **V2**: Always trigger C+1, B unchanged.  
   - For **V3**: If LOW, trigger C+1 and D+1.  
3. **Simultaneous Changes**: Adjust all affected tanks' levels at once.  
4. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.  

#### **Verification**  
- Confirm that adjustments follow the specified valve rules and comparison logic.  
- Ensure all changes occur simultaneously and tanks are clamped to zero if necessary.  

#### **Constraints / Guardrails**  
- Only the specified valve's adjustment rules are applied.  
- Other valves remain inactive.  
- No external factors affect the adjustment logic.  

[reuse skill: tank-comparison-adjustment | when: comparison result | provides: level adjustment]
