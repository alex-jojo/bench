---
name: state-prediction-r12-h16
description: |
  Skill: Button Action Rules and Relationship Classification
---

### Skill: Button Action Rules and Relationship Classification

**Supported Rules:**
- **K1 (AB):** Toggles between adding/removing **AE** and **AB**. 
  - When **AE** is absent, pressing K1 adds **AE**. 
  - When **AB** is absent, pressing K1 adds **AB**. 
  - Pressing K1 again removes **AE** if it exists. 
- **K2 (CD):** Adds **CD** if it is not present. 
- **K3 (BE):** Adds **AD** if it is not present. 

**Applicability:**
- The relationship between the inspection pair’s stations is determined by the current track set. 
- For **K1**, the pre-press relationship between **AB** is **disconnected** if **AB** is absent (e.g., initial state). 
- For **K2**, the pre-press relationship between **CD** is **disconnected** if **CD** is absent (e.g., initial state). 
- For **K3**, the pre-press relationship between **BE** is **direct** if **BE** exists (e.g., after step 3). 

**Unresolved Cases:**
- The exact rule for **K1**’s toggling behavior (e.g., why **AE** is added first, then **AB**) is not fully generalized. 
- **K3**’s action (adding **AD**) may depend on unstated conditions not observed in the trajectory. 

**Observations from Trajectory H16:**
- **K1**’s first press added **AE** (disconnected **AB** → remains disconnected). 
- **K1**’s second press added **AB** (disconnected **AB** → becomes direct). 
- **K2**’s press added **CD** (disconnected **CD** → becomes direct). 
- **K3**’s press added **AD** (disconnected **BE** → remains direct). 

**Example Cases:**
- **K1** (AB) in initial state: **disconnected** → after press, **AE** is added (but **AB** remains disconnected). 
- **K3** (BE) in step 4: **direct** (BE exists) → after press, **AD** is added (BE remains direct). 

This skill applies to future tasks where the inspection pair and track state are known, allowing prediction of the relationship and button effects.
