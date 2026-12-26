---
name: state-prediction-tk06-h07
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

### Skill: Valve Effects Based on Tank Comparisons  
**Applicability:** Derived from trajectory H07, where each valve's effect depends on the comparison of its assigned tanks before opening.  

**Rules:**  
1. **V1 (A and B):**  
   - **HIGH (A > B):** A increases by 1.  
   - **EQUAL (A == B):** B decreases by 1.  
   - **LOW (A < B):** Unobserved; potential rule: B increases by 1 (inferred from symmetry).  

2. **V2 (B and C):**  
   - **HIGH (B > C):** C increases by 1.  
   - **EQUAL (B == C):** B increases by 2.  
   - **LOW (B < C):** Unobserved; potential rule: B increases by 1 (inferred from symmetry).  

3. **V3 (C and D):**  
   - **LOW (C < D):** D decreases by 1.  
   - **EQUAL (C == D):** Unobserved; potential rule: D increases by 1 (inferred from symmetry).  
   - **HIGH (C > D):** Unobserved; potential rule: C decreases by 1 (inferred from symmetry).  

**Unresolved Cases:**  
- **V1 (LOW):** No observed example; assumes B increases by 1.  
- **V2 (LOW):** No observed example; assumes B increases by 1.  
- **V3 (HIGH):** No observed example; assumes C decreases by 1.  
- **V3 (EQUAL):** No observed example; assumes D increases by 1.  

**Evidence:**  
- Trajectory H07 shows V1's EQUAL case (A == B) reduces B by 1.  
- V2's EQUAL case (B == C) increases B by 2.  
- V3's LOW case (C < D) reduces D by 1.  

**Notes:**  
- Rules apply only to the observed comparisons. Untested cases may behave differently.  
- Changes are applied simultaneously to connected tanks, with levels clamped at 0 if negative.  

This skill is provisional and based on the provided trajectory. Alternative explanations exist for untested scenarios.
