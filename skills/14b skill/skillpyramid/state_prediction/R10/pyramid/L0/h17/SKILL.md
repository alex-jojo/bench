---
name: state-prediction-r10-h17
description: |
  Skill: Button Action Rules for Track Map Edits
---

### Skill: Button Action Rules for Track Map Edits

**Supported Rules:**

1. **K1 (AB):**
   - **If AB is disconnected:** Add the direct track **AB**.
   - **If AB is direct:** Remove the direct track **AB**.
   - *Evidence:*  
     - Trajectory H17, Step 2: K1 pressed when AB was disconnected (initial tracks: AE, BC, DE) → added AB.  
     - Trajectory H17, Step 5: K1 pressed when AB was direct (before: AB, BC, BE) → removed AB.

2. **K2 (CD):**
   - **If CD is disconnected:** Remove a track connected to **D** (e.g., DE).  
   - *Evidence:*  
     - Trajectory H17, Step 4: K2 pressed when CD was disconnected (initial tracks: AB, AE, BC, BE, DE) → removed DE.

3. **K3 (BE):**
   - **If BE is indirect:** Add the direct track **BE**.  
   - *Evidence:*  
     - Trajectory H17, Step 3: K3 pressed when BE was indirectly connected (via A) → added BE.  
   - **If BE is disconnected:** Remove a track connected to **A** (e.g., AD).  
     - *Evidence:* Trajectory H17, Step 1: K3 pressed when BE was disconnected → removed AD.  
   - **If BE is direct:** Add a track connected to **A** (e.g., AC).  
     - *Evidence:* Trajectory H17, Step 5: K3 pressed when BE was direct → added AC.  

**Unresolved Cases:**  
- K3's behavior when BE is direct (Step 5) introduces ambiguity. The addition of AC (not BE) contradicts a strict toggle rule. This may indicate a secondary dependency (e.g., adding a track connected to A) but requires further data to confirm.  

**Application:**  
Use these rules to predict edits based on the inspection pair's pre-press relationship. For K3, prioritize the "indirect → add BE" and "disconnected → remove A-connected track" rules, and treat direct BE cases as untested unless more evidence emerges.
