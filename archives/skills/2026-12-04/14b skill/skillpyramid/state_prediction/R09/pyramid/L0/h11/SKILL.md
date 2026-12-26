---
name: state-prediction-r09-h11
description: |
  Skill for Button Actions Based on Trajectory H11
---

### Skill for Button Actions Based on Trajectory H11

**Supported Rules:**
1. **K1 (AB):**  
   - If the assigned pair **AB is indirect** (connected via other stations), **add the track AB**.  
     - *Evidence:* Step 3: AB was indirect (via D), and pressing K1 added AB.  
   - If the assigned pair **AB is disconnected**, **remove a track connected to A** (e.g., AE).  
     - *Evidence:* Step 0: AB was disconnected, and pressing K1 removed AE (connected to A).  

2. **K2 (CD):**  
   - If the assigned pair **CD is direct** (track exists), **remove the track CD**.  
     - *Evidence:* Step 1: CD was direct, and pressing K2 removed CD.  
   - If the assigned pair **CD is disconnected**, **add a track connected to D** (e.g., BD).  
     - *Evidence:* Step 2: CD was disconnected, and pressing K2 added BD (connected to D).  

3. **K3 (BE):**  
   - If the assigned pair **BE is indirect** (connected via other stations), **remove a track connected to D** (e.g., AD).  
     - *Evidence:* Step 4: BE was indirect (via D), and pressing K3 removed AD (connected to D).  

**Unresolved Cases:**  
- The action for **K1 when AB is disconnected** (removing AE) and **K3 when BE is indirect** (removing AD) are specific to this trajectory and may not generalize without further testing.  
- The rule for **K2 when CD is disconnected** (adding BD) is consistent with the trajectory but requires confirmation in other states.  

**Applicability:**  
- These rules apply to the observed trajectory **H11** and are derived from the relationship (direct/indirect/disconnected) of the assigned pair before the button press.  
- Other possibilities (e.g., K1 removing a different track when AB is disconnected) are untested and cannot be ruled out.
