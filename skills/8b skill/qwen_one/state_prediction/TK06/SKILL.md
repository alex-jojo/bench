

### Skill for Predicting Water Tank Levels After Valve Opening

**Rules for Valve Effects:**

Each valve affects all four tanks based on the comparison between its assigned tanks. The rules are as follows:

#### **V1 (A and B):**
- **HIGH (A > B):** Increase A by 1.  
- **EQUAL (A == B):** Decrease B and C by 1.  
- **LOW (A < B):** Decrease A by 1.  

#### **V2 (B and C):**
- **HIGH (B > C):** Increase C by 1, decrease D by 1.  
- **EQUAL (B == C):** Increase A by 1.  
- **LOW (B < C):** Decrease C by 1, decrease D by 1.  

#### **V3 (C and D):**
- **HIGH (C > D):** Increase D by 1.  
- **EQUAL (C == D):** Increase A by 1.  
- **LOW (C < D):** Decrease D by 1.  

---

**Applicability:**  
These rules apply when a valve is opened **exactly once**, and the other valves remain inactive. Changes occur **simultaneously** across all tanks, with levels clamped to 0 if negative.  

**Unresolved Cases:**  
- **H06's step 2 (V2 opened with B=2, C=1):** Expected rule (C+1, D-1) matches the outcome, but the earlier assumption of A+1 was incorrect. This highlights that **V2's HIGH case does not always affect A**.  
- **H05's step 2 (V3 opened with C=7, D=6):** Rule (D+1) matches the outcome, but other examples (e.g., H01) show **V3's HIGH case may also affect B**.  

**Example Trajectory:**  
For **H01** (V2 opened with B=3, C=3):  
- **Comparison:** EQUAL → Increase A by 1 → Result: [11,3,3,2].  

**Note:** Always verify against the latest trajectory data to resolve ambiguities.