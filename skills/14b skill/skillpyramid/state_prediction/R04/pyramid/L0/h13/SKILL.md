---
name: state-prediction-r04-h13
description: |
  **Skill: Button Press Effects Based on Inspection Pair Relationships**
---

**Skill: Button Press Effects Based on Inspection Pair Relationships**

**Supported Rules:**
- **K1 (AB):**  
  - *If the relationship between A and B is indirect (no direct track, but connected via other stations)*, pressing K1 **adds AB**.  
  - *Example:* Trajectory H13, step 4 (before: no AB; after: AB added).  

- **K2 (CD):**  
  - *If the relationship between C and D is disconnected (no route exists)*, pressing K2 **adds CD**.  
  - *Example:* Trajectory H13, step 3 (before: no CD or path between C/D; after: CD added).  
  - *If the relationship between C and D is indirect (connected via other stations)*, pressing K2 **removes a track** (e.g., BD) that is part of the existing path.  
  - *Example:* Trajectory H13, step 1 (before: C-D connected via B; after: BD removed).  

- **K3 (BE):**  
  - *If the relationship between B and E is indirect (connected via other stations)*, pressing K3 **adds a track** (e.g., AC) that connects to a station in the inspection pair’s path.  
  - *Example:* Trajectory H13, step 5 (before: B-E connected via A; after: AC added).  

**Applicability:**  
- These rules apply based on the pre-press relationship of the inspection pair (direct, indirect, or disconnected).  
- The edit target depends on the relationship: adding the inspection pair’s track (if disconnected) or removing a track from the existing indirect path.  

**Unresolved Cases:**  
- **K2 (CD):** What happens if C and D are directly connected? The trajectory does not test this scenario.  
- **K3 (BE):** Why AC was added in step 5 (not directly related to BE) is not fully explained. Alternative explanations (e.g., adding a track connected to the path) remain plausible.  

**Evidence:**  
- Trajectory H13 steps 1, 3, 4, and 5 confirm the rules for K1, K2, and K3.  
- Failed episodes or other trajectories may refine these rules further.
