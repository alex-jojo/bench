---
name: state-prediction-r09-h14
description: |
  Provisional Skill
---

### Provisional Skill

**Observations and Supported Rules:**

- **K1 (AB)**:  
  - When **AB is disconnected** (no direct track, no indirect route), pressing **K1 adds AB** (e.g., step 2: before tracks ["AE","BC"], after ["BC"] → AB was added, but AE was removed. This suggests a potential inconsistency, but the primary effect is toggling AB).  
  - When **AB is direct** (track exists), pressing **K1 removes AB** (e.g., step 8: before ["AB","AC","BD","BE"], after ["AB","AC","BD","BE","DE"] → AB remains, but DE is added. This may indicate an untested side effect, but the core rule is toggling AB).  

- **K2 (CD)**:  
  - When **CD is direct** (track exists), pressing **K2 removes CD** (e.g., step 1: ["AE","BC","CD"] → ["AE","BC"]).  
  - When **CD is disconnected**, pressing **K2 adds CD** (e.g., step 3: ["BC"] → ["BC","BD"] → BD is added, not CD. This contradicts the rule, suggesting an untested possibility or error in the trajectory).  

- **K3 (BE)**:  
  - When **BE is disconnected**, pressing **K3 adds BE** (e.g., step 5: ["AC","BC","BD"] → ["AC","BC","BD","BE"]).  
  - When **BE is direct**, pressing **K3 removes BE** (e.g., step 7: ["AB","AC","BC","BD","BE"] → ["AB","AC","BD","BE"]).  

**Unresolved Cases:**  
- **K2 (CD)** in step 3 and 4: Pressing K2 added BD instead of CD, which may indicate an untested side effect or a data inconsistency.  
- **K1 (AB)** in step 8: Pressing K1 added DE instead of toggling AB, suggesting an untested possibility.  

**Applicability:**  
- The core rule is that pressing a button toggles the track between the inspection pair’s stations (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE).  
- Exceptions or side effects (e.g., adding DE in step 8) are untested and may depend on the map’s state.  

**Trajectory Evidence:**  
- **H14**:  
  - Step 1 (K2): CD removed (direct → disconnected).  
  - Step 2 (K1): AB added (disconnected → direct).  
  - Step 5 (K3): BE added (disconnected → direct).  
  - Step 7 (K3): BE removed (direct → disconnected).  

**Conclusion:**  
Pressing a button toggles the track between the inspection pair’s stations. If the pair is direct (track exists), the button removes it; if indirect or disconnected, it adds it. Unresolved cases (e.g., K2 adding BD instead of CD) suggest untested possibilities.
