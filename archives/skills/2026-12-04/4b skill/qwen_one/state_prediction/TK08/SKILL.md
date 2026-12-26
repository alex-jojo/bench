

**Skill: Valve Effects Based on Tank Comparisons**  
**Rules:**  
1. **V1 (A & B):**  
   - **LOW (A < B):** B → -1, D → +1.  
   - **EQUAL (A = B):** A → +1, B → -1.  
   - **HIGH (A > B):** B → +1.  

2. **V2 (B & C):**  
   - **LOW (B < C):** C → -1.  
   - **EQUAL (B = C):** B → -1.  
   - **HIGH (B > C):** B → +1, C → -1.  

3. **V3 (C & D):**  
   - **LOW (C < D):** C → -1, D → +1.  
   - **EQUAL (C = D):** C → -1.  
   - **HIGH (C > D):** D → +1.  

**Applicability:**  
- **H01:** V1 (LOW → B-1, D+1), V2 (HIGH → B+1, C-1), V3 (LOW → C-1, D+1).  
- **H02:** V2 (EQUAL → B-1), V1 (LOW → B-1, D+1).  
- **H03:** V3 (EQUAL → C-1, but A+1 observed; inconsistency).  
- **H04:** V1 (HIGH → B+1), V3 (LOW → C-1, D+1).  

**Unresolved Cases:**  
- **H03:** V3 (EQUAL) causes A+1 but C/D unchanged, conflicting with rule.  
- **H11:** V3 (EQUAL) results in C-1, but D remains same (rule applies).  

**Citations:**  
- **Trajectory H01:** V1 (LOW → B-1, D+1), V2 (HIGH → B+1, C-1), V3 (LOW → C-1, D+1).  
- **Trajectory H02:** V2 (EQUAL → B-1), V1 (LOW → B-1, D+1).  
- **Trajectory H03:** V3 (EQUAL → C-1, but A+1 observed; inconsistency).  

**Note:** Rules are derived from consistent patterns in trajectories, with exceptions noted for unresolved cases.