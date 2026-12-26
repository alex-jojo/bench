

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Rules Derived from Trajectories:**

1. **K2 (CD)**
   - **If the relationship between C and D is "direct" (CD exists):**  
     **Remove CD.**  
     *Example:* H03, H06, H08.  
   - **If the relationship is "disconnected" (CD does not exist):**  
     **Add CD.**  
     *Example:* H01, H06, H12.  

2. **K3 (BE)**
   - **If the relationship between B and E is "direct" (BE exists):**  
     **Add AD.**  
     *Example:* H05, H06, H16, H19.  
   - **If the relationship is "disconnected" (BE does not exist):**  
     **Add BE.**  
     *Example:* H03, H14 (partial evidence).  

3. **K1 (AB)**
   - **If the relationship between A and B is "disconnected":**  
     **Add AB.**  
     *Example:* H07, H13, H19.  
   - **If the relationship is "direct" (AB exists):**  
     **Remove AB.**  
     *Example:* H05 (inconsistent; see below).  
   - **Uncertainty:**  
     In H05, pressing K1 (AB direct) removed BE instead of AB. This suggests a potential exception or a missing rule for indirect relationships.  

---

**Unresolved Cases:**  
- **K1 (AB):** Inconsistent behavior when AB is direct (e.g., H05). Further data is needed to confirm whether the rule is to remove AB or target another track.  
- **K3 (BE):** No clear rule for "indirect" relationships (B and E connected via other stations).  

**Trajectory Citations:**  
- **K2:** H01, H03, H06, H08.  
- **K3:** H05, H06, H16, H19.  
- **K1:** H07, H13, H19 (disconnected case).  

**Applicability:**  
- Rules for K2 are robust and consistently validated.  
- Rules for K1 and K3 require further testing for edge cases (e.g., indirect relationships).  

**Note:** The skill assumes that edits target the inspection pair’s track unless overridden by specific patterns (e.g., K3 adding AD when BE is direct).