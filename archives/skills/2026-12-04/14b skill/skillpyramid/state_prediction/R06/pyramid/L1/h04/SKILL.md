---
name: state-prediction-r06-h04
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Observed Effects from Trajectory H04:**

1. **K2 (CD):**  
   - **Before:** Tracks are `AC`, `AD`, `BD`, `BE`.  
   - **Action:** Pressing K2 (CD).  
   - **After:** Track `AC` is removed.  
   - **Classification of CD pair before press:** Indirect (C connected to A, D connected to A; no direct CD track).  
   - **Observation:** Pressing K2 removed a track (`AC`) connected to **C** (one of the pair's stations).  

2. **K1 (AB):**  
   - **Before:** Tracks are `AD`, `BD`, `BE`.  
   - **Action:** Pressing K1 (AB).  
   - **After:** Track `CD` is added.  
   - **Classification of AB pair before press:** Indirect (A connected to D, B connected to D; no direct AB track).  
   - **Observation:** Pressing K1 added a track (`CD`) not directly related to AB, but connected to **D** (a station adjacent to both A and B).  

3. **K3 (BE):**  
   - **Before:** Tracks are `AD`, `BD`, `CD`.  
   - **Action:** Pressing K3 (BE).  
   - **After:** Track `AD` is removed.  
   - **Classification of BE pair before press:** Disconnected (no BE track, but A is connected to D).  
   - **Observation:** Pressing K3 removed a track (`AD`) connected to **A** (one of the pair's stations in BE).  

---

**Supported Rules (from H04):**  
- **K2 (CD):** Removes a track connected to **C** (e.g., `AC`) when present.  
- **K1 (AB):** Adds a track (`CD`) not directly related to AB but connected to **D** (adjacent to A and B).  
- **K3 (BE):** [reuse skill: button-toggle-be-track | when: K3 pressed | provides: toggle BE track]

**Unresolved Cases:**  
- The effect of K1 (AB) adding `CD` is unexplained by the pair AB and requires further data.  
- K3 (BE) removes tracks unrelated to BE in some cases (e.g., `AD`), suggesting a broader rule (e.g., removing tracks connected to one of the pair's stations).  
- No evidence confirms or rules out these effects in other states.  

**Limitations:**  
- This skill is derived from a single trajectory and may not generalize.  
- The action logic appears inconsistent with the inspection pairs (e.g., K2 affects C, not CD).  

**Future Considerations:**  
- Test K2 on a map with CD present to confirm if it toggles CD.  
- Investigate K1's effect on AB directly (e.g., does it add AB?).  
- Determine if K3 consistently removes tracks connected to B or E.
