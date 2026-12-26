---
name: state-prediction-r05-h03
description: |
  Provisional Skill for Instance H03
---

```markdown
### Provisional Skill for Instance H03

**Rules Observed from Trajectory H03:**

1. **K1 (AB inspection pair):**
   - **If AB is disconnected:** Add AB.  
     *(Observed in Step 1: AB was added when AB was disconnected.)*
   - **If AB is direct (present):** Add DE.  
     *(Observed in Step 4: DE was added when AB was already present.)*

2. **K2 (CD inspection pair):**
   - **If CD is disconnected:** Remove AE.  
     *(Observed in Step 2: AE was removed when CD was disconnected.)*
   - **If CD is indirect (connected via E):** Add BC.  
     *(Observed in Step 5: BC was added when CD was connected through E.)*

3. **K3 (BE inspection pair):**
   - **If BE is indirect (connected via A):** Add CE.  
     *(Observed in Step 3: CE was added when BE was connected through A.)*

**Unresolved Cases:**
- The effect of K1 when AB is indirect (if ever encountered) is unknown.
- The effect of K2 when CD is direct (if ever encountered) is unknown.
- The effect of K3 when BE is disconnected or direct is unknown.

**Trajectory Evidence:**
- **H03 Step 1:** K1 added AB (disconnected → direct).
- **H03 Step 2:** K2 removed AE (CD disconnected).
- **H03 Step 3:** K3 added CE (BE indirect).
- **H03 Step 4:** K1 added DE (AB direct).
- **H03 Step 5:** K2 added BC (CD indirect).

**Conclusion:**
This skill applies the observed edits based on the inspection pair's pre-press relationship. Rules are provisional and depend on the specific state of the map at the time of the button press.
```
