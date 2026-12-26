---
name: state-prediction-r11-h02
description: |
  Provisional Skill for Instance H02
---

### Provisional Skill for Instance H02

**Observed Rules:**
- **K1 (AB):**  
  - If the inspection pair (AB) is **direct** (track AB exists), **remove AB**.  
  - *Evidence:* Step 2 (before: AB present, after: AB removed).  
  - *Unresolved:* No other examples for K1 when AB is indirect or disconnected.

- **K2 (CD):**  
  - If the inspection pair (CD) is **indirect** (connected via B), **add CD**.  
  - *Evidence:* Step 4 (before: CD absent, after: CD added).  
  - *Unresolved:* No examples for K2 when CD is direct or disconnected.

- **K3 (BE):**  
  - If the inspection pair (BE) is **indirect** (connected via C), **remove CE**.  
  - *Evidence:* Step 1 (before: BE indirect via C-E, after: CE removed).  
  - If the inspection pair (BE) is **disconnected**, **add AE**.  
  - *Evidence:* Step 3 (before: BE disconnected, after: AE added).  
  - *Unresolved:* No examples for K3 when BE is direct or other disconnected configurations.

**Unresolved Cases:**
- K1's behavior when AB is indirect (e.g., Step 5: added BE instead of AB) is untested and inconsistent with existing rules.  
- No evidence for K2 when CD is direct or disconnected.  
- No evidence for K3 when BE is direct or other disconnected configurations beyond adding AE.  

**Conclusion:**  
The rules for K1 and K2 are supported by single examples, while K3 has two distinct cases. All other scenarios remain untested.
