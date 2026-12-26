---
name: state-prediction-r05-h09
description: |
  Provisional Skill for Button Press Effects
---

### Provisional Skill for Button Press Effects

**Observed Rules:**

1. **K1 (AB):**  
   - **If A and B are disconnected** (no direct or indirect path), **add AB**.  
   - **If A and B are indirectly connected**, **remove a track connected to A** (e.g., AC in trajectory H09).  
   - **If A and B are directly connected**, **remove AB**.  

2. **K2 (CD):**  
   - **If C and D are directly connected**, **remove CD**.  
   - **If C and D are disconnected**, **add CD** (e.g., this rule is untested in trajectory H09, as pressing K2 in a disconnected state had no effect).  

3. **K3 (BE):**  
   - **If B and E are indirectly connected**, **add BE**.  
   - **If B and E are directly connected**, **remove a track connected to B** (e.g., BD in trajectory H09).  

**Evidence from Trajectory H09:**  
- **K1** removed AC (track connected to A) when A and B were indirectly connected.  
- **K2** removed CD (direct connection) and later failed to add CD (untested case).  
- **K3** added BE (indirect) and later removed BD (direct).  

**Unresolved Cases:**  
- The rule for **K2** when C and D are disconnected (add CD) is untested in this instance (trajectory H09 step 4). The lack of change may indicate a missing rule or an exception.  

**Supported Rules:**  
- K1 and K3 follow clear patterns based on the inspection pair's relationship.  
- K2's behavior is partially supported (remove direct, add disconnected), but the disconnected case remains unconfirmed.  

**Skill Summary:**  
- Use **K1** to remove tracks connected to A when A and B are indirectly connected.  
- Use **K2** to remove CD when C and D are directly connected.  
- Use **K3** to add BE when B and E are indirectly connected or remove tracks connected to B when BE is direct.  
- **Unresolved:** K2's behavior when C and D are disconnected (trajectory H09 step 4).
