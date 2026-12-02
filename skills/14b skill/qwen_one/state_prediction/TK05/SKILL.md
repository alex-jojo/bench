

### Skill: Valve Action Rules Based on Tank Comparisons

**Applicable to Valves V1, V2, V3**  
When a valve is opened, the changes to the four tanks depend on the comparison between the two connected tanks (LEFT vs RIGHT) and the valve's identity. The rules are as follows:

---

#### **V1 (A and B)**  
- **HIGH (A > B)**:  
  - A decreases by 1, B increases by 1, D increases by 1.  
  - *Example*: H05, H07 (A=5, B=2 → A=4, B=3, D=11).  
- **LOW (A < B)**:  
  - A decreases by 1.  
  - *Example*: H06, H08 (A=6, B=6 → A=5, B=6).  
- **EQUAL (A = B)**:  
  - A decreases by 1.  
  - *Example*: H08 (A=6, B=6 → A=5, B=6).  

---

#### **V2 (B and C)**  
- **HIGH (B > C)**:  
  - C increases by 1.  
  - *Example*: H01 (B=4, C=3 → C=4).  
- **LOW (B < C)**:  
  - A increases by 1, C increases by 1.  
  - *Example*: H02 (B=4, C=2 → A=6, C=3).  
- **EQUAL (B = C)**:  
  - A decreases by 1, C increases by 1.  
  - *Example*: H03 (B=7, C=5 → A=5, C=6).  

---

#### **V3 (C and D)**  
- **HIGH (C > D)**:  
  - B decreases by 1, D decreases by 1.  
  - *Example*: H04 (C=7, D=3 → B=8→7, D=3→2).  
- **LOW (C < D)**:  
  - B decreases by 1, C increases by 1, D increases by 1.  
  - *Example*: H02 (C=2, D=4 → B=4→3, C=2→3, D=4→5).  
- **EQUAL (C = D)**:  
  - D increases by 1.  
  - *Example*: H09 (C=9, D=9 → D=9→10).  

---

**Unresolved Cases**:  
- **H01 Step 3** (V3, C=5 < D=9): No change occurred, contradicting the LOW rule (B-1, C+1, D+1). This may indicate an exception (e.g., budget constraints) or an error in the trajectory.  
- **H13–H20**: Some trajectories failed (reward 0), suggesting the rules may not apply universally or that budget exhaustion or other constraints override the rules.  

**Note**: Always ensure tank levels do not drop below zero after applying changes.