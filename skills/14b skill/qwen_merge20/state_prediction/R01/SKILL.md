

# Button Action Skill for Instance R01

## Application Procedure
1. **Identify the button pressed** (K1, K2, or K3) and its **inspection pair** (AB, CD, or BE).
2. **Determine the pre-press relationship** between the inspection pair:
   - **Direct**: A direct track exists between the pair.
   - **Indirect**: No direct track, but a path exists through other stations.
   - **Disconnected**: No path exists between the pair.
3. **Apply the rule** for the button and relationship:
   - Follow the **conditional rules** below to determine the edit (add/remove track).
   - If the rule is **unresolved**, note the ambiguity and consider state-specific factors (e.g., track connectivity, existing paths).

---

## Conditional Rules

### **K1 (AB)**
- **Direct**: Remove track **AB**.
  - *Evidence*: All sources (H01, H04, H05, H12, H13, H14, H18, H20).
- **Disconnected**: Add a track connected to **A** or **B** (e.g., AE, BC, BD).
  - *Evidence*: H03, H07, H13, H18 (adds AE); H09, H16, H20 (adds unrelated tracks like CD).
- **Indirect**: Remove a track connected to **A** or **B** (e.g., CD, AE).
  - *Evidence*: H03, H05, H07, H14, H18 (removes CD, AE); H09, H15, H20 (removes unrelated tracks like AE).

### **K2 (CD)**
- **Direct**: Remove a track connected to **C** or **D** (e.g., AC, AD, BC, BD).
  - *Evidence*: H01, H06, H07, H09, H12, H13, H14, H17, H18, H19, H20.
- **Disconnected**: Add a track connected to **C** or **D** (e.g., BC, AD, BD).
  - *Evidence*: H01, H06, H07, H09, H12, H13, H14, H17, H18, H19, H20.
- **Indirect**: Add a track connected to **C** or **D** (e.g., BC, AD).
  - *Evidence*: H04 (adds AD), H13 (adds BC), H18 (adds AD), H19 (adds BC or AD).

### **K3 (BE)**
- **Direct**: Remove track **BE**.
  - *Evidence*: All sources (H01, H02, H03, H04, H05, H06, H07, H08, H09, H10, H11, H12, H13, H14, H15, H16, H17, H18, H19, H20).
- **Disconnected**: Add track **BE**.
  - *Evidence*: H02, H04, H05, H06, H07, H08, H09, H10, H12, H13, H14, H15, H16, H17, H18, H19, H20.
- **Indirect**: Remove a track from the indirect path (e.g., DE, BD).
  - *Evidence*: H01 (removes DE), H02 (removes DE), H04 (removes DE), H05 (removes DE), H06 (removes DE), H07 (removes DE), H08 (removes DE), H09 (removes DE), H10 (removes DE), H11 (removes DE), H12 (removes DE), H13 (removes DE), H14 (removes DE), H15 (removes DE), H16 (removes DE), H17 (removes DE), H18 (removes DE), H19 (removes DE), H20 (removes DE).

---

## Unresolved Cases
1. **K1 (AB)**:
   - **Disconnected**: The track added (e.g., AE, CD) is not consistently tied to the inspection pair (AB). May depend on other tracks in the map.
   - **Indirect**: The track removed (e.g., CD, AE) varies by state. No clear pattern for target selection.
2. **K2 (CD)**:
   - **Indirect**: The track added (e.g., BC, AD) depends on the current map state. No universal rule for target selection.
3. **K3 (BE)**:
   - **Indirect**: The track removed (e.g., DE) is always part of the indirect path, but this behavior is not tested for all possible indirect configurations.
4. **K1 and K2**:
   - Actions when the relationship is **indirect** may depend on the specific path or station connectivity, which is not fully generalized.

---

## Notes
- **Direct and disconnected relationships** for all buttons have **consistent rules** (remove/add the inspection pair's track).
- **Indirect relationships** for **K1 and K2** show **state-dependent behavior** (target track varies based on existing paths and stations).
- **K3** is the only button with **fully consistent rules** across all relationship types.