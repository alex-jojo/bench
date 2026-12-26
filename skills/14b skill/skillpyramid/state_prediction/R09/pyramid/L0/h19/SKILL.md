---
name: state-prediction-r09-h19
description: |
  **Skill:**
---

**Skill:**  
- **K1:** When inspection pair AB is *direct* (track AB exists), pressing K1 adds **DE**.  
  - Observed in H19: AB was direct → added DE.  
  - Unresolved: Behavior for AB *indirect* or *disconnected* not tested.  

- **K2:** When inspection pair CD is *direct* (track CD exists), pressing K2 removes **CD**. When CD is *disconnected* (no path between C and D), pressing K2 adds **BD**.  
  - Observed in H19: CD direct → removed CD; CD disconnected → added BD.  
  - Unresolved: Behavior for CD *indirect* (e.g., path via other stations) not tested.  

- **K3:** When inspection pair BE is *direct* (track BE exists), pressing K3 removes **BE**. When BE is *disconnected* (no path between B and E), pressing K3 adds **BE**.  
  - Observed in H19: BE direct → removed BE; BE disconnected → added BE.  
  - Unresolved: Behavior for BE *indirect* (e.g., path via A-D-E) not tested (only disconnected case seen).  

**Note:** Rules are inferred from H19's steps. Unresolved cases (e.g., indirect relationships) remain untested.
