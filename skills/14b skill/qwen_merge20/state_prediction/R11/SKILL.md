

# Button Press Skill for Track Map Editing

## Application Procedure
1. **Identify the inspection pair** (AB for K1, CD for K2, BE for K3) based on the button pressed.
2. **Determine the pre-press relationship** between the pair:
   - **Direct**: Track exists between the two stations.
   - **Indirect**: No direct track, but connected via other stations.
   - **Disconnected**: No path exists between the stations.
3. **Apply the rule** for the button and relationship (see Conditional Rules below).
4. **If the relationship is untested** (e.g., BE is indirect for K3), apply the most supported fallback action (e.g., add/remove a track connected to one of the pair's stations).

---

## Conditional Rules

### **K1 (AB)**
- **Direct (AB exists):**  
  - **Remove AB** (supported in H01, H03, H06, H07, H10, H14, H16, H20).
- **Disconnected (no path between A and B):**  
  - **Add BE** (H06, H14, H16).  
  - *Unresolved:* Some sources suggest removing CD (H19) or adding AB (H20) in specific states.
- **Indirect (A-B connected via other stations):**  
  - **Add BE** (H06, H14, H16).  
  - *Unresolved:* H03 and H19 suggest adding AB or removing CD in some cases.

---

### **K2 (CD)**
- **Direct (CD exists):**  
  - **Remove a track connected to D** (e.g., AD in H01, H06, H15, H19; or DE in H07).  
- **Disconnected (no path between C and D):**  
  - **Add CD** (H01, H07, H14, H16, H20).  
  - *Unresolved:* Some sources suggest adding DE (H03, H04) or other tracks in specific states.
- **Indirect (C-D connected via other stations):**  
  - **Add CD** (H07, H11, H17).  
  - *Unresolved:* H03 and H04 suggest adding DE in some cases.

---

### **K3 (BE)**
- **Direct (BE exists):**  
  - **Remove BE** (H03, H07, H11, H17).  
  - *Unresolved:* H16 and H19 suggest adding AC instead of removing BE.
- **Disconnected (no path between B and E):**  
  - **Add AE** (H01, H03, H06, H11, H19).  
  - *Unresolved:* H07 and H17 suggest adding BE in some cases.
- **Indirect (B-E connected via other stations):**  
  - **Remove a track on the indirect path** (e.g., CE in H03, H07, H11, H17).  
  - *Unresolved:* H04 and H19 suggest adding BE or other tracks.

---

## Unresolved Cases
1. **K1 (AB):**  
   - When AB is disconnected, adding AB (H20) vs. adding BE (H06) or removing CD (H19) are conflicting.
2. **K2 (CD):**  
   - When CD is disconnected, adding CD (H01) vs. adding DE (H03, H04) are inconsistent.
3. **K3 (BE):**  
   - When BE is direct, removing BE (H03) vs. adding AC (H16) are conflicting.
4. **Indirect Relationships:**  
   - Rules for indirect states (e.g., K3 removing CE) are supported, but behavior for BE indirect (e.g., adding BE) is untested.

---

## Notes
- **Priority:** Use the most frequently observed action for each (direct → remove; disconnected → add; indirect → modify path).
- **Fallback:** If the relationship is untested, target a track connected to one of the pair's stations (e.g., K1 → B, K2 → D, K3 → E).
- **Exceptions:** Conflicts in H03, H04, H16, and H19 suggest context-dependent edits, but no general rule is confirmed.