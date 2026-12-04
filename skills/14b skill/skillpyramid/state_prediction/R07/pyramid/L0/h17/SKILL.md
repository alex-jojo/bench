---
name: state-prediction-r07-h17
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Observations from Trajectory H17:**

- **K2 (CD):**  
  - When CD is **direct** (present), pressing K2 **removes** CD (step 2).  
  - When CD is **disconnected** (absent), pressing K2 **adds** a track **between B and E** (step 4).  
  - When CD is **disconnected**, pressing K2 **removes AD** (step 3), which is inconsistent with the hypothesis.  

- **K3 (BE):**  
  - When BE is **disconnected**, pressing K3 **adds DE** (step 1).  
  - When BE is **direct** (present), pressing K3 **removes BE** (step 6).  

- **K1 (AB):**  
  - When AB is **direct** (present), pressing K1 **adds CE** (step 5) or **adds AC** (step 7).  

**Supported Rules:**  
1. **K2 (CD):**  
   - If CD is **direct**, pressing K2 removes CD.  
   - If CD is **disconnected**, pressing K2 may add a **different track** (e.g., BE or remove AD). This is **unresolved** due to conflicting outcomes (steps 3 and 4).  

2. **K3 (BE):**  
   - If BE is **disconnected**, pressing K3 **adds DE** (step 1).  
   - If BE is **direct**, pressing K3 **removes BE** (step 6).  

3. **K1 (AB):**  
   - If AB is **direct**, pressing K1 **adds CE** or **adds AC** (steps 5 and 7). This is **unresolved** as the action depends on the current map state.  

**Unresolved Cases:**  
- **K2 (CD):** The effect when CD is disconnected (steps 3 and 4) is inconsistent (removes AD vs. adds BE).  
- **K1 (AB):** The action (adding CE or AC) depends on the map state, not the inspection pair.  

**Conclusion:**  
Pressing a button toggles the inspection pair's track **only when the pair is direct**. Otherwise, the action may vary unpredictably (e.g., K2 adds BE or removes AD when CD is disconnected). This suggests **incomplete evidence** for the rule, but the observed behavior aligns with toggling the inspection pair's track when it is direct.  

**Skill:**  
- **K2 (CD):** Removes CD if direct; otherwise, action is **untested**.  
- **K3 (BE):** Removes BE if direct; adds DE if disconnected.  
- **K1 (AB):** Adds CE or AC if AB is direct (untested possibility).  

**Evidence:**  
- K2 removes CD (step 2) and adds BE (step 4).  
- K3 removes BE (step 6) and adds DE (step 1).  
- K1 adds CE (step 5) and AC (step 7) when AB is direct.  

**Note:** The same action (e.g., K2) may have different effects depending on the map state, and some behaviors (e.g., K2 when CD is disconnected) remain untested.
