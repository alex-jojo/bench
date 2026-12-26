---
name: state-prediction-r08-h02
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Rules Observed from Trajectory H02:**

1. **K1 (AB):**  
   - **When AB is disconnected (no direct or indirect route)**: Pressing K1 adds **CE**.  
   - *Evidence*: Step 3 (before: no AB or path; after: added CE).  

2. **K2 (CD):**  
   - **When CD is indirect (connected via other stations)**: Pressing K2 removes **BC**.  
     *Evidence*: Step 1 (before: CD connected via A/B; after: removed BC).  
   - **When CD is disconnected (no route)**: Pressing K2 adds **DE**.  
     *Evidence*: Step 4 (before: CD disconnected; after: added DE to connect D to E).  

3. **K3 (BE):**  
   - **When BE is disconnected**: Pressing K3 removes **AD**.  
     *Evidence*: Step 2 (before: BE disconnected; after: removed AD).  
   - **When BE is indirect (connected via D)**: Pressing K3 adds **CD**.  
     *Evidence*: Step 5 (before: BE connected via D; after: added CD).  

**Unresolved Cases:**  
- The rule for K3 (BE) removing AD when disconnected is untested in other states.  
- No evidence for K2 (CD) when direct (e.g., CD already present).  
- No evidence for K1 (AB) when direct or indirect (only tested when disconnected).  

**Application:**  
Use these rules to predict edits based on the inspection pair’s pre-press relationship. For example, if K2 is pressed and CD is indirect, remove BC; if disconnected, add DE.  

**Caveat:**  
These rules apply to this instance but may vary in other states. Always verify relationships before applying edits.
