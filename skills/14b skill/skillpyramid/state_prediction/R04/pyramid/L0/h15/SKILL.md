---
name: state-prediction-r04-h15
description: |
  Provisional Skill for Instance H15
---

### Provisional Skill for Instance H15

**Supported Rules:**
1. **K2 (CD):**  
   - *When the relationship between C and D is disconnected (no direct track or path), pressing K2 adds CD.*  
   - *When the relationship is direct (CD exists), pressing K2 removes CD.*  
   - **Evidence:** Step 4 (CD added from disconnected state), Step 8 (CD removed from direct state).  

2. **K1 (AB):**  
   - *When the relationship between A and B is indirect (connected via other stations), pressing K1 adds AB.*  
   - **Evidence:** Step 6 (A-B connected via C; AB added).  
   - **Untested:** Whether K1 removes a track (e.g., AD in Step 2) when the relationship is disconnected.  

3. **K3 (BE):**  
   - *When the relationship between B and E is direct (BE exists), pressing K3 removes BE.*  
   - **Evidence:** Step 1 (BE removed from direct state).  
   - **Untested:** Whether K3 adds BE when the relationship is disconnected (Step 3/5 actions are ambiguous).  

**Unresolved Cases:**  
- K1’s behavior when the A-B relationship is disconnected (Step 2: AD removed, not AB).  
- K3’s target track when the B-E relationship is disconnected (Step 3/5: added DE/AC, not BE).  

**Conclusion:**  
Use K2 to toggle CD based on C-D connectivity. Use K1 to add AB when A-B are indirectly connected. Use K3 to remove BE when it’s present. Avoid assumptions about other edits without further evidence.  

---  
**Trajectory ID:** H15  
**Observations:**  
- K2 reliably toggles CD (Steps 4, 8).  
- K1 adds AB when A-B are indirectly connected (Step 6).  
- K3 removes BE when direct (Step 1).
