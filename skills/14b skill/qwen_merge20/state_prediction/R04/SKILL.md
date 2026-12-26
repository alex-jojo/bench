

# Button Action Skill for Instance R04

## Application Procedure
1. **Identify the inspection pair** (AB for K1, CD for K2, BE for K3) based on the button pressed.
2. **Determine the pre-press relationship** between the inspection pair stations (direct, indirect, disconnected).
3. **Apply the rule** for the inspection pair and its relationship.
4. **Handle unresolved cases** by checking for contextual clues or defaulting to the most commonly observed action.

---

## Conditional Rules

### **K1 (AB)**
- **If the relationship between A and B is disconnected (no path exists):**  
  - **Add track AB.**  
  - *Evidence:* H01, H02, H04, H10, H15, H17.  

- **If the relationship is direct (AB exists):**  
  - **Add track CE** (unrelated to AB).  
  - *Evidence:* H01, H06, H08, H19.  
  - *Unresolved:* Some sources (H17) suggest removing AB, but this is inconsistent.  

- **If the relationship is indirect (connected via other stations):**  
  - **Add track AB.**  
  - *Evidence:* H01, H17.  
  - *Unresolved:* H14 suggests removing AD (unrelated to AB) in this case.  

---

### **K2 (CD)**
- **If the relationship between C and D is disconnected (no path exists):**  
  - **Add track CD.**  
  - *Evidence:* H02, H04, H08, H13, H14, H15, H17, H18.  

- **If the relationship is direct (CD exists):**  
  - **Remove track CD.**  
  - *Evidence:* H02, H15, H17, H20.  

- **If the relationship is indirect (connected via other stations):**  
  - **Remove a track from the indirect path** (e.g., BD).  
  - *Evidence:* H02, H04, H08, H13, H17.  
  - *Unresolved:* H11 suggests removing BE when CD is direct, which is inconsistent.  

---

### **K3 (BE)**
- **If the relationship between B and E is direct (BE exists):**  
  - **Remove track BE.**  
  - *Evidence:* H02, H03, H05, H07, H10, H15, H17, H20.  

- **If the relationship is disconnected (no path exists):**  
  - **Add a track connected to B or E** (e.g., DE, AC).  
  - *Evidence:* H02, H03, H06, H10, H13, H14, H16.  
  - *Unresolved:* The target track (DE vs. AC) varies unpredictably.  

- **If the relationship is indirect (connected via other stations):**  
  - **Add a track that strengthens connectivity** (e.g., AC).  
  - *Evidence:* H03, H13, H16.  
  - *Unresolved:* H06 and H14 suggest adding unrelated tracks (e.g., AC, DE).  

---

## Unresolved Cases

1. **K1 (AB) when direct:**  
   - Conflicting actions: Adding CE (H01, H06, H08) vs. removing AB (H17).  
   - *Recommendation:* Prioritize adding CE unless the map state suggests otherwise.  

2. **K2 (CD) when direct:**  
   - H11 suggests removing BE when CD is direct, which may be an anomaly.  
   - *Recommendation:* Default to removing CD unless the map state indicates an indirect path.  

3. **K3 (BE) when disconnected:**  
   - Target track (DE, AC, etc.) is not consistently determined.  
   - *Recommendation:* Add a track connected to E (e.g., DE) as a default.  

4. **K1 (AB) when indirect or disconnected:**  
   - H14 suggests removing AD when AB is disconnected, which is unrelated to the inspection pair.  
   - *Recommendation:* Add AB unless the map state explicitly contradicts this.  

---

## Notes
- The same button may target unrelated tracks (e.g., K1 adding CE, K3 adding DE) based on the map state.  
- Prioritize rules with the most supporting evidence (e.g., K2's direct/disconnected toggling).  
- Use contextual clues (e.g., existing tracks) to resolve ambiguities in unresolved cases.