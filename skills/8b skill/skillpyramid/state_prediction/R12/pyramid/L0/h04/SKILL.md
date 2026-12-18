---
name: state-prediction-r12-h04
description: |
  Skill: Button Effects and Relationship Classification
---

### Skill: Button Effects and Relationship Classification

**Supported Rules**  
- **K1 (AB)**: Toggles the track **AB**.  
- **K2 (CD)**: Toggles the track **CD**.  
- **K3 (BE)**: Toggles the track **BE**.  

**Applicability**  
- Pressing a button toggles the track corresponding to its inspection pair.  
- The relationship (direct, indirect, disconnected) between the inspection pair is determined by the presence of the track before the button press.  

**Observations**  
- **Trajectory H04**:  
  - **Step 1 (K1)**: Before pressing K1 (AB), the track **AB** is absent. Stations A and B are **disconnected**. After pressing K1, **AB** is added, making them **directly connected**.  
  - **Step 2 (K3)**: Before pressing K3 (BE), the track **BE** is absent. Stations B and E are **disconnected**. After pressing K3, **BE** is added, making them **directly connected**.  
  - **Step 3 (K2)**: Before pressing K2 (CD), the track **CD** is present. Stations C and D are **directly connected**. After pressing K2, **CD** is removed, making them **disconnected**.  

**Unresolved Cases**  
- **Trajectory H04 Step 2**: The after-state includes **BD** instead of **BE**. This contradicts the expected toggle of **BE**. Possible explanations:  
  - A typo in the trajectory (e.g., "BE" should be "BD").  
  - An untested possibility: The button's effect might target a different track (e.g., **BD**) when the inspection pair is **BE**. However, this is inconsistent with the stated rule that the inspection pair directly selects the track.  

**Conclusion**  
The skill assumes that each button toggles its inspection pair's track. Relationships are classified based on the track's presence before the press. The trajectory's inconsistency in Step 2 highlights a potential edge case requiring further validation.
