---
name: state-prediction-r04-h08
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Observed Rules from Trajectory H08:**

1. **K1 (AB inspection pair):**
   - **If AB is indirect** (no direct track, but connected via other stations):  
     Pressing K1 **adds AB**.  
     *Example*: Step 1 of H08 (AB was indirect → added AB).
   - **If AB is direct** (track AB exists):  
     Pressing K1 **adds CE**.  
     *Example*: Step 2 of H08 (AB was direct → added CE).

2. **K2 (CD inspection pair):**
   - **If CD is indirect** (C and D connected via B):  
     Pressing K2 **removes BD**.  
     *Example*: Step 3 of H08 (CD indirect → removed BD).
   - **If CD is disconnected** (no path between C and D):  
     Pressing K2 **adds CD**.  
     *Example*: Step 4 of H08 (CD disconnected → added CD).
   - **If CD is direct** (track CD exists):  
     Pressing K2 **removes AB**.  
     *Example*: Step 5 of H08 (CD direct → removed AB).

**Unresolved Cases:**
- The rule for K1 when AB is direct (adding CE) lacks a clear pattern or justification from the trajectory.
- The rule for K2 when CD is direct (removing AB) is arbitrary and not explained by the inspection pair or station connections.
- No evidence is provided for K3 (BE inspection pair) in this trajectory, so its behavior remains untested.

**Applicability:**
- These rules apply to the observed transitions in H08. Other possibilities (e.g., K1 toggling AB or K2 affecting other tracks) are not ruled out by the evidence.  
- Trajectory H08 supports these rules, but further testing is needed to confirm consistency.
