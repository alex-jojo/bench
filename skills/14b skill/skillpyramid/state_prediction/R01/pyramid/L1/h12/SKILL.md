---
name: state-prediction-r01-h12
description: |
  Provisional Skill for Button Actions Using Track Toggle Logic
---

### Provisional Skill for Button Actions Using Track Toggle Logic

**Supported Rules:**

1. **K1 (AB):**  
   - **When** the relationship between A and B is **direct**, **remove AB**.  
   - *Evidence:* Trajectory H12, step 3: AB was present before K1 press, and removed afterward.  

2. **K3 (BE):**  
   - **When** B and E are **disconnected**, **add BE**.  
   - **When** B and E are **directly connected**, **remove BE**.  
   - *Evidence:* Trajectory H12, steps 1 (added BE) and 4 (removed BE).  

3. **K2 (CD):**  
   - **When** C and D are **disconnected**, **add CD**.  
   - *Evidence:* Trajectory H12, step 2: CD was disconnected, and CD was added (original rule updated to align with shared logic).  

**Workflow Adjustments:**  
- For all buttons, use the [reuse skill: track-toggle-based-on-relationship | when: button press | provides: track modification based on relationship state].  
- This skill handles:  
  - Direct relationship: Remove the inspection pair's direct track.  
  - Disconnected relationship: Add the inspection pair's direct track.  
  - Indirect relationship: Delegate to [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path].  

**Unresolved Cases:**  
- **K2 (CD):** No evidence for actions when C and D are **directly connected** or **indirectly connected**.  
- **K1 (AB):** No evidence for actions when A and B are **disconnected** or **indirectly connected**.  

**Applicability:**  
- Rules apply to the observed relationships in the trajectory.  
- Other scenarios (e.g., K2 with CD connected) remain untested and require further data.  

**Trajectory ID:** H12.
