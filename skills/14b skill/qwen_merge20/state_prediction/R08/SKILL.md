

```markdown
# Skill: Button Press Effects Based on Inspection Pair Relationships

## Application Procedure

1. **Determine the pre-press relationship** of the inspection pair (direct, indirect, disconnected) by checking if a direct track exists, or if a path exists through other stations, or if no path exists.
2. **Apply the rule** for the button and relationship (see Conditional Rules below).
3. **Modify the map** by adding or removing the specified track. If no exact rule exists, assume the action may depend on the current map state or is untested.

---

## Conditional Rules

### **K1 (AB)**
- **Direct (AB track exists):**  
  - **Action:** Remove **AB**.  
  - *Evidence:* H07, H13, H16, H17 (e.g., step 6: AB removed).  
- **Indirect (AB not directly connected but path exists):**  
  - **Action:** Add **AB**.  
  - *Evidence:* H01, H03, H05, H08, H13, H16 (e.g., step 5: AB added).  
- **Disconnected (no path between A and B):**  
  - **Action:** Add **CE** (or AB in some cases).  
  - *Evidence:* H01, H08, H20 (e.g., step 3: CE added).  
  - *Unresolved:* H13 and H16 suggest adding AB, but this may depend on the map state.

---

### **K2 (CD)**
- **Direct (CD track exists):**  
  - **Action:** Add **AC**.  
  - *Evidence:* H04, H08, H13, H15 (e.g., step 4: AC added).  
  - *Unresolved:* No evidence for removing CD.  
- **Indirect (CD connected via other stations):**  
  - **Action:** Remove **BC**.  
  - *Evidence:* H01, H03, H07, H13 (e.g., step 1: BC removed).  
- **Disconnected (no path between C and D):**  
  - **Action:** Add **DE**.  
  - *Evidence:* H01, H02, H03, H08, H13, H15, H20 (e.g., step 2: DE added).

---

### **K3 (BE)**
- **Direct (BE track exists):**  
  - **Action:** Remove **BE**.  
  - *Evidence:* H01, H02, H03, H07, H13, H14, H16, H17, H19 (e.g., step 1: BE removed).  
- **Indirect (BE connected via other stations):**  
  - **Action:** Add **CD**.  
  - *Evidence:* H03, H07, H13, H14, H15, H19 (e.g., step 6: CD added).  
- **Disconnected (no path between B and E):**  
  - **Action:** Remove **AD**.  
  - *Evidence:* H03, H07, H13, H19 (e.g., step 2: AD removed).  
  - *Unresolved:* H04, H06 suggest removing unrelated tracks (e.g., AD or BD), but this may depend on the map state.

---

## Unresolved Cases

1. **K1 (AB) when disconnected:**  
   - Conflicting evidence: Some sources (H01, H08, H20) suggest adding **CE**, while others (H13, H16) suggest adding **AB**.  
   - *Uncertainty:* Whether the action depends on the presence of intermediate tracks (e.g., E) or the overall connectivity state.

2. **K2 (CD) when direct:**  
   - Only one rule (add **AC**) is supported (H04, H08, H13, H15), but no evidence for removing CD.  
   - *Uncertainty:* Whether this rule generalizes to all states.

3. **K3 (BE) when disconnected:**  
   - Most sources suggest removing **AD**, but H04 and H06 show removal of unrelated tracks (e.g., BD).  
   - *Uncertainty:* Whether the target track depends on proximity to the inspection pair or other factors.

4. **K1 (AB) when direct:**  
   - Some sources (H01, H06, H09) suggest removing tracks connected to B (e.g., BD), while others (H13, H16) remove AB directly.  
   - *Uncertainty:* Whether the action depends on the presence of other tracks.

---

## Notes

- **Consistency:** Rules for **K2 (CD)** and **K3 (BE)** are more consistent across sources than **K1 (AB)**.  
- **Map State Dependency:** The choice of target tracks (e.g., CE, DE, AC, CD) may depend on the current map state, not just the relationship.  
- **Unverified Scenarios:** Actions for **K1 (AB) when disconnected**, **K2 (CD) when direct**, and **K3 (BE) when disconnected** require further testing to confirm.
```