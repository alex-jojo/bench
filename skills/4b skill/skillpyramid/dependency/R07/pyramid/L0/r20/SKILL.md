---
name: dependency-r07-r20
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Required Output Preservation**  
The observations establish that the required output **"source_rows"** must be explicitly present in the worksheet for publication to succeed. Performing the **map_lines** operation replaces **source_rows** with **mapped_rows**, which invalidates the deliverable. This rules out the possibility of using **map_lines** when the required output is **"source_rows"**.  

**Untested Possibility**:  
An untested scenario is whether **source_rows** can be retained alongside **mapped_rows** (e.g., through a hybrid approach). However, the tool description explicitly states that **map_lines** replaces **source_rows** with **mapped_rows**, making coexistence impossible.  

**Alternative Explanation**:  
The publication rejection may also stem from incomplete expansions (e.g., **period_expanded** or **store_expanded** not being fully applied), but the trajectory confirms these were completed. The critical failure lies in the replacement of **source_rows** by **map_lines**, which directly contradicts the deliverable’s requirement.  

**Applicability**:  
This rule applies to work orders where the required output is **"source_rows"** and **map_lines** is used. Future steps must avoid **map_lines** unless the deliverable explicitly accepts **mapped_rows**.  

**Trajectory ID**: R20  
**Observations**:  
- **source_rows** was present after step 3 but replaced by **mapped_rows** in step 4.  
- **Publication was rejected** due to missing **source_rows** at step 6.
