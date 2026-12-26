

### Skill for Valve Actions

**Rule Summary:**

For each valve, the effect on all four tanks depends on the comparison between the assigned tanks before opening the valve:

---

**V1 (A vs B):**
- **HIGH (A > B):**  
  - A increases by 1, C decreases by 1, D increases by 1 (B remains unchanged).  
  - *Evidence:* H01, H04, H08, H19.  
- **EQUAL (A = B):**  
  - B increases by 1 (others unchanged).  
  - *Evidence:* H02, H03, H09, H12.  
- **LOW (A < B):**  
  - B decreases by 1, D increases by 1 (A and C unchanged).  
  - *Evidence:* H01, H03, H02, H08, H15.  

---

**V2 (B vs C):**
- **HIGH (B > C):**  
  - A increases by 1, B decreases by 1, D decreases by 1 (C unchanged).  
  - *Evidence:* H04, H06, H13, H17.  
- **LOW (B < C):**  
  - D increases by 1 (others unchanged).  
  - *Evidence:* H01, H03, H08, H15.  
- **EQUAL (B = C):**  
  - **Unresolved.** Inconsistent changes observed:  
    - *Case 1:* B decreases by 1, D increases by 1 (H18).  
    - *Case 2:* A increases by 1, C decreases by 1 (H15).  
  - *Note:* Requires further data to resolve.  

---

**V3 (C vs D):**
- **EQUAL (C = D):**  
  - A increases by 1, B increases by 1, D decreases by 1 (C unchanged).  
  - *Evidence:* H01, H02, H04, H10.  
- **LOW (C < D):**  
  - D decreases by 1 (others unchanged).  
  - *Evidence:* H03, H04, H08, H15.  
- **HIGH (C > D):**  
  - **Unresolved.** No observed cases in the provided trajectories.  

---

**Unresolved Cases:**  
- V2 EQUAL and V3 HIGH require additional data to confirm consistent rules.  
- Trajectory IDs with conflicting evidence: H15, H18.  

This skill applies to all trajectories where the valve action aligns with the observed comparison and rules. Unresolved cases should be validated with further examples.