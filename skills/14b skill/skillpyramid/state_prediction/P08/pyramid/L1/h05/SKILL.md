---
name: state-prediction-p08-h05
description: |
  Provisional Skill for Instance P08 with Toggle Reuse
---

### Provisional Skill for Instance P08

#### Glyph g1
**Observed Behavior**:  
- Clicking a **g1** cell triggers a value toggle.  
  - Example: In trajectory **H05**, clicking **I** (g1, value 1) changed it to 0. Later, clicking **I** (g1, value 0) changed it to 1.  
  - Example: Clicking **E** (g1) in other contexts (not shown here) would follow the same rule.  

**Application**:  
- When a **g1** cell is clicked, [reuse skill: toggle-cell-value | when: cell click | provides: value inversion]. Neighboring cells remain unchanged based on current observations.  

#### Glyph g2
**Observed Behavior**:  
- Clicking a **g2** cell triggers a value toggle.  
  - Example: In trajectory **H05**, clicking **C** (g2, value 0) changed it to 1. Later, clicking **G** (g2, value 1) changed it to 0.  
  - Example: Clicking **D** (g2) or **F** (g2) would follow the same rule.  

**Application**:  
- When a **g2** cell is clicked, [reuse skill: toggle-cell-value | when: cell click | provides: value inversion]. Neighboring cells remain unchanged based on current observations.  

#### Glyph g3
**Observed Behavior**:  
- No clicks on **g3** cells were recorded in trajectory **H05**.  
  - Buttons **A**, **F**, and **H** have **g3**, but they were not clicked in the provided data.  

**Application**:  
- **Unresolved**: The transition rule for **g3** is unknown based on the given evidence. Further observations are required.  

---

### Summary of Evidence
- **g1** and **g2** trigger [reuse skill: toggle-cell-value | when: cell click | provides: value inversion] in **H05**.  
- **g3** has no observed behavior in this trajectory.  
- No evidence of neighbor effects for **g1**/**g2** in this data.  
- Rules apply to the clicked cell only, based on current observations.  

**Unresolved Cases**:  
- **g3**'s behavior is not determined by this trajectory.  
- The possibility of neighbor effects for **g1**/**g2** remains untested.
