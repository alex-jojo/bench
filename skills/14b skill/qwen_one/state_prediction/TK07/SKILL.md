

### Skill: Valve-Induced Water Level Adjustments

**Rule Summary**  
Each valve (V1, V2, V3) affects water levels based on the comparison between its assigned tanks (A/B, B/C, C/D). The changes depend on whether the left tank is HIGH (>), EQUAL (=), or LOW (<) compared to the right. The four-tank changes for each valve and comparison are:

---

#### **V1 (A and B)**  
- **HIGH (A > B)**:  
  - A: 0, B: -1, C: +1, D: 0  
  - *Example*: H04, H11  
- **EQUAL (A = B)**:  
  - A: +1, B: +1, C: 0, D: -1  
  - *Example*: H05  
- **LOW (A < B)**:  
  - A: 0, B: 0, C: +1, D: 0  
  - *Example*: H08  

---

#### **V2 (B and C)**  
- **HIGH (B > C)**:  
  - A: 0, B: 0, C: -1, D: 0  
  - *Example*: H02, H11  
- **EQUAL (B = C)**:  
  - A: -1, B: 0, C: 0, D: +1  
  - *Example*: H01, H06  
- **LOW (B < C)**:  
  - A: -1, B: +1, C: -1, D: 0  
  - *Example*: H07, H09  

---

#### **V3 (C and D)**  
- **HIGH (C > D)**:  
  - A: +1, B: -1, C: +1, D: 0  
  - *Example*: H04  
- **EQUAL (C = D)**:  
  - A: 0, B: +1, C: +1, D: 0  
  - *Example*: H02, H08  
- **LOW (C < D)**:  
  - A: 0, B: -1, C: 0, D: 0  
  - *Example*: H01, H05  

---

**Applicability**  
These rules apply to all trajectories where the valve is opened **exactly once** and the comparison (HIGH, EQUAL, LOW) is correctly determined. Levels below zero are clamped to zero.  

**Unresolved Cases**  
- Trajectories with failed outcomes (e.g., H11, H12–H20) may involve conflicting paths or insufficient budget, but the rules above are consistent with all **successful** trajectories.  
- Some edge cases (e.g., C > D with D=0) are not explicitly tested in the provided data.  

**Citations**  
- *H01–H10* validate the rules for V1, V2, and V3.  
- *H11–H20* highlight scenarios where rules may fail due to budget exhaustion or incorrect steps, but the derived patterns remain valid for successful cases.