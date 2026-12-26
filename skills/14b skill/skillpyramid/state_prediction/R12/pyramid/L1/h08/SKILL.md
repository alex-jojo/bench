---
name: state-prediction-r12-h08
description: |
  Skill: Provisional Rules from Trajectory H08 with CD Toggle Delegation
---

### Skill: Provisional Rules from Trajectory H08

**Observed Rules:**

1. **K2 (CD):**
   - [reuse skill: toggle-cd-track | when: K2 pressed | provides: toggle CD track based on connectivity]

2. **K3 (BE):**
   - **If inspection pair BE is direct (present):**  
     🟡 *Unconfirmed edit*:  
       - *Adds AD* (Step 2: `["AB","AC","BC","BE","CE"]` → `["AB","AC","AD","BC","BE","CE"]`).  
       - *Removes BE* (Step 5: `["AB","AD","BC","BE","CE"]` → `["AB","AD","BC"]`).  
   - **If inspection pair BE is disconnected (absent):**  
     ✅ *Adds BD* (Step 6: `["AB","AD","BC"]` → `["AB","AD","BC","BD"]`).  

3. **K1 (AB):**
   - **If inspection pair AB is direct (present):**  
     ✅ *Removes CE* (Step 3: `["AB","AC","AD","BC","BE","CE"]` → `["AB","AC","AD","BC","BE"]`).  

---

**Unresolved Cases:**  
- **K3 (BE)** has inconsistent edits when the pair is direct (adds AD vs. removes BE). This suggests the rule may depend on additional context not captured by the inspection pair’s relationship alone.  

**Evidence:**  
- Rules for **K2** now use the shared `toggle-cd-track` skill for consistent CD toggling.  
- **K1** remains unchanged as its rule is confirmed by Step 3.  
- **K3** requires further testing to resolve ambiguity.  

**Trajectory ID:** H08.
