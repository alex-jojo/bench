---
name: state-prediction-r09-h02
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Supported Rules:**

- **When the inspection pair is disconnected**, pressing the button **adds the track between them**.  
  - *Evidence*:  
    - Trajectory H02, step 5: K3 (BE) added BE when B and E were disconnected.  
    - Trajectory H02, step 6: K1 (AB) added AB when A and B were connected via indirect path (A-E-B).  

- **When the inspection pair is connected (direct or indirect)**, pressing the button **adds the direct track between them**.  
  - *Evidence*:  
    - Trajectory H02, step 6: K1 (AB) added AB when A and B were indirectly connected.  
    - Trajectory H02, step 7: K1 (AB) added DE (though this does not align with the inspection pair AB, it may indicate an exception or secondary rule).  

**Unresolved Cases:**  
- **K2 (CD)**:  
  - Step 1: Removed CD (direct) → aligns with "remove if connected."  
  - Step 2: Added AC (not CD) when C and D were indirectly connected → contradicts the rule.  
  - *Possibility*: K2 may toggle tracks unrelated to its inspection pair under certain conditions, but this is untested.  

- **K3 (BE)**:  
  - Step 3: Removed AD when B and E were indirectly connected → may indicate removing a track on the indirect path, but this is not consistently observed.  

**Conclusion:**  
The primary rule is to **add the track between the inspection pair if they are disconnected** or **add the direct track if they are connected**. Exceptions (e.g., K2 in step 2, K3 in step 3) remain untested or require further evidence to confirm.  

**Skill Summary:**  
> **When the inspection pair is disconnected, press the button to add their track. If connected (directly or indirectly), press to add the direct track between them.**  
> - *Supported by*: H02 steps 5–6.  
> - *Unresolved*: K2’s behavior in step 2 and K3’s removal of AD in step 3.
