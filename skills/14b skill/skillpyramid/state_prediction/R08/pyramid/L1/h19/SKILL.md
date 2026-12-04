---
name: state-prediction-r08-h19
description: |
  Provisional Skill for Button Actions with Shared Toggle Logic
---

### Provisional Skill for Button Actions

**Observed Rules:**
- **K3 (BE):**  
  - If the pair **BE** is **direct** (track present), pressing **K3** **removes** the track.  
    - *Evidence:* Step 3 (before: BE present → after: BE removed).  
  - If the pair **BE** is **disconnected** (no track), pressing **K3** **adds** the track.  
    - *Evidence:* Step 5 (before: BE disconnected → after: CD added instead of BE; **untested** due to conflicting outcome).  

- **K2 (CD):**  
  - If the pair **CD** is **disconnected**, pressing **K2** **adds** the track.  
    - *Evidence:* Step 4 (before: CD disconnected → after: CD added).  

**Unresolved Cases:**  
- **K1 (AB):** No consistent rule is supported. In step 1, pressing **K1** when **AB** is direct (present) does not remove AB (still present in after state), but **BD** is removed instead. This contradicts the expected behavior of toggling the inspection pair's track.  
- **K3 (BE):** Step 5 shows pressing **K3** when **BE** is disconnected adds **CD** instead of **BE**, which may indicate an untested possibility or an error in the trajectory.  

**Core Behavior:**  
The toggle logic for inspection pairs (AB, CD, BE) is now delegated to the shared skill `[reuse skill: button-toggle-inspection-pair-track | when: button press | provides: toggle inspection pair track based on connectivity]`. This handles the standard case where the button press affects only the assigned pair's track.  

**Conclusion:**  
The core rule of toggling the inspection pair's track is now a reusable operation. However, unresolved cases (K1 and K3 step 5) remain as exceptions where the actual outcome deviates from the expected behavior. These anomalies are noted in the constraints but do not invalidate the shared capability.
