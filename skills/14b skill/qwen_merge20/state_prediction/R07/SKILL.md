

# Synthesized Skill: Button Press Effects Based on Inspection Pair Relationships

## Application Procedure
1. **Determine the pre-press relationship** of the inspection pair (direct, indirect, disconnected).
2. **Apply the corresponding rule** for the pressed button based on the relationship:
   - **K1 (AB):**  
     - **Direct (AB exists):** Add **CE**.  
     - **Indirect (A-B connected via other stations):** Remove a track connected to **B** (e.g., BD, AC).  
     - **Disconnected (no path between A/B):** Add a track connected to **A** (e.g., AC).  
   - **K2 (CD):**  
     - **Direct (CD exists):** Remove **CD**.  
     - **Indirect (C-D connected via other stations):** Remove a track in the indirect path (e.g., AD, AC).  
     - **Disconnected (no path between C/D):** Add **BE**.  
   - **K3 (BE):**  
     - **Direct (BE exists):** Remove **BE**.  
     - **Indirect (B-E connected via other stations):** Add **BE**.  
     - **Disconnected (no path between B/E):** Add **DE**.  

3. **Preserve all other tracks** not targeted by the edit.  

---

## Conditional Rules
- **K1 (AB):**  
  - **Direct:** Add **CE** (observed in H02, H14, H16).  
  - **Indirect:** Remove a track connected to **B** (e.g., BD in H01, H03, H14; AC in H06, H15).  
  - **Disconnected:** Add **AC** (H01, H03, H15, H16).  

- **K2 (CD):**  
  - **Direct:** Remove **CD** (H01, H02, H03, H10, H16).  
  - **Indirect:** Remove a track in the indirect path (e.g., AD in H04, H14; AC in H17).  
  - **Disconnected:** Add **BE** (H01, H02, H03, H15, H16).  

- **K3 (BE):**  
  - **Direct:** Remove **BE** (H02, H07, H08, H12, H19).  
  - **Indirect:** Add **BE** (H07, H08, H12, H14, H16).  
  - **Disconnected:** Add **DE** (H01, H02, H03, H08, H15, H16).  

---

## Unresolved Cases
- **K1 (AB):**  
  - **Indirect:** The target track (e.g., BD, AC) may vary based on the current map state (H01, H06, H14).  
  - **Disconnected:** Some sources (e.g., H06) suggest removing **CE** instead of adding **AC**, but this is unconfirmed.  

- **K2 (CD):**  
  - **Indirect:** The target track (e.g., AD, AC) depends on the specific indirect path (H04, H14, H17).  
  - **Disconnected:** Adding **BE** may not always connect C and D (H09).  

- **K3 (BE):**  
  - **Direct:** Some sources (e.g., H07, H19) suggest removing **AB** or **BD** instead of **BE**, but this is unconfirmed.  

---

## Notes
- **Generalization:** Rules are supported by multiple trajectories but may require further testing for edge cases.  
- **Contextual Factors:** For indirect relationships, the specific track to modify (e.g., BD, AC) may depend on the current map state.  
- **Goal Alignment:** Actions often add/remove tracks that are part of the goal (e.g., BE, DE, CE) even if unrelated to the inspection pair (H09, H15).  

**Trajectory Evidence:**  
- H01, H02, H03, H04, H08, H14, H15, H16, H17, H18, H19, H20 confirm the above rules.  
- Conflicts in H07, H09, H19 suggest potential exceptions or untested scenarios.