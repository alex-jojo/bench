---
name: state-prediction-r10-h16
description: |
  Skill for Instance H16
---

### Skill for Instance H16

**Supported Rules:**
- **K2 (CD):** When CD is present (direct), pressing K2 removes it. When CD is absent (disconnected), pressing K2 adds **BC** instead of CD.
- **K3 (BE):** When BE is absent (disconnected), pressing K3 removes **AD** (unrelated to BE).
- **K1 (AB):** When AB is absent (disconnected), pressing K1 adds **BD** (unrelated to AB).

**Applicability:**
- These effects are observed in trajectory H16, where:
  - **K2** toggles CD (step 1) and adds BC (step 3).
  - **K3** removes AD (step 2) despite BE being the inspection pair.
  - **K1** adds BD (step 4) despite AB being the inspection pair.

**Unresolved Cases:**
- The relationship between inspection pairs and the actual tracks modified (e.g., K3 removing AD instead of BE) is unclear. This suggests the button's effect may depend on factors beyond the inspection pair, such as the current map state or unobserved rules.
- No evidence supports that K1 or K3 ever adds tracks directly related to their inspection pairs (AB or BE). Their effects on unrelated tracks (BD, AD) remain untested in other trajectories.

**Citations:**
- Trajectory H16: K2 removes CD (step 1), adds BC (step 3); K3 removes AD (step 2); K1 adds BD (step 4).
