

### Skill: Track Toggle Based on Inspection Pair Relationship

**Rules:**
- **K2 (CD)**:  
  - If the inspection pair **CD** is **direct** (track CD exists), **remove CD**.  
  - If **disconnected** (no CD track), **add BE**.  
  *Evidence*:  
  - H01: CD direct → removed.  
  - H02: CD disconnected → BE added.  
  - H03: CD direct → removed.  
  - H09: CD disconnected → BE added.  

- **K3 (BE)**:  
  - If the inspection pair **BE** is **disconnected**, **add DE**.  
  *Evidence*:  
  - H02: BE disconnected → DE added.  
  - H03: BE disconnected → DE added.  
  - H07: BE disconnected → DE added.  
  - *Exception*: H05, H19: BE disconnected → BE added (conflict; unresolved).  

- **K1 (AB)**:  
  - If the inspection pair **AB** is **disconnected**, **add AC**.  
  *Evidence*:  
  - H09: AB present → AC added (conflict; AB was already present).  
  - H15: AB present → AC added (conflict).  
  - *Unresolved*: Inconsistent behavior; may depend on other tracks or budget constraints.  

**Applicability**:  
- Rules apply when the inspection pair's relationship is **direct** or **disconnected**.  
- **Indirect** cases (e.g., BE connected via other stations) are not explicitly addressed in the data.  

**Unresolved Cases**:  
- K3's action when BE is disconnected (adds DE vs. BE).  
- K1's effect when AB is already present.  

**Trajectory Cites**:  
- H01, H02, H03, H09 for K2.  
- H02, H03, H07 for K3.  
- H09, H15 for K1.