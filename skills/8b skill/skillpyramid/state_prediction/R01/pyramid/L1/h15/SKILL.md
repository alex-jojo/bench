---
name: state-prediction-r01-h15
description: |
  Skill: Button Press Effects and Relationship Classification with Reuse
---

### Skill: Button Press Effects and Relationship Classification

**Supported Rules:**  
- **K1 (AB):** Toggles the AB track.  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** Toggles the BE track.  

**Applicability:**  
Each button press toggles the track corresponding to its inspection pair. The relationship (direct, indirect, disconnected) between the inspection pair's stations is determined by the **current state of tracks** before the press.  

---

[reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press state | provides: direct/indirect/disconnected classification]

**Unresolved Cases:**  
- **Ambiguity in Indirect Paths:**  
  - If multiple paths exist, the relationship is still classified as **direct** if the track exists, or **indirect** if it does not.  
  - Example: If AB is removed but A→C→B exists, the relationship is **indirect** (not direct).  

- **Edge Cases with No Tracks:**  
  - If all tracks are removed, all pairs become **disconnected**.  

---

### Example from Trajectory H15:
- **Step 1 (K3: BE):**  
  - Before: BE is present → **direct**.  
  - After: BE removed → check for indirect paths (e.g., B→D→C→A→E). If no path exists, relationship becomes **disconnected**.  

- **Step 2 (K1: AB):**  
  - Before: AB is present → **direct**.  
  - After: AB removed → check for indirect paths (e.g., A→C→B). If no path exists, relationship becomes **disconnected**.  

- **Step 3 (K2: CD):**  
  - Before: CD is present → **direct**.  
  - After: CD removed → check for indirect paths (e.g., C→A→B→D). If no path exists, relationship becomes **disconnected**.  

---

### Key Observations:
- **Button Press Effects:**  
  Each button press **toggles** the track, not adds/removes arbitrarily.  
- **Relationship Determination:**  
  Always depends on the **current state** of the map, not the goal.  
- **Indirect Connections:**  
  Must be verified explicitly (e.g., via BFS/DFS logic) if the direct track is absent.
