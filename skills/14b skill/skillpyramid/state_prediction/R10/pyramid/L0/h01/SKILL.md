---
name: state-prediction-r10-h01
description: |
  Skill: Button Actions Based on Inspection Pair Relationships
---

### Skill: Button Actions Based on Inspection Pair Relationships

**Rules Observed:**
- **K1 (AB):**  
  - *If B and A are disconnected:* Add **AB** (e.g., Step 2 of H01).  
  - *If B and A are directly connected:* Remove **AB** (untested, but implied by Step 8 of H01, though AE was removed instead—conflict noted).  

- **K3 (BE):**  
  - *If B and E are disconnected:* Add **BE** (Step 3 of H01).  
  - *If B and E are indirectly connected:* Add **BE** (Step 3 of H01).  
  - *If B and E are directly connected:* Remove **BE** (untested, but implied by Step 4 of H01, though AC was added instead—conflict noted).  

- **K2 (CD):**  
  - *If C and D are disconnected:* Add **CD** (untested, but Step 5 of H01 removed **DE** instead—conflict noted).  

**Applicability:**  
- The button’s action targets the **inspection pair’s track** (e.g., K1 → AB, K3 → BE) **only when the relationship is disconnected or indirect**.  
- **Conflicts:** Some steps (e.g., Step 1 of H01, Step 4 of H01) show edits to unrelated tracks (e.g., AD, AC), suggesting additional, untested rules or exceptions.  

**Unresolved Cases:**  
- Actions on unrelated tracks (e.g., Step 1: K3 removes AD instead of BE) are unexplained.  
- No evidence yet for removing the inspection pair’s track when it is directly connected (e.g., K3 removing BE).  

**Supported Rules (Based on H01):**  
- Pressing a button **adds the inspection pair’s track** if the stations are **disconnected or indirectly connected**.  
- **Exceptions** exist (e.g., Step 1), but the above pattern holds for confirmed cases.  

**Citations:**  
- **H01-Step2:** K1 adds AB (disconnected A-B).  
- **H01-Step3:** K3 adds BE (indirect B-E).  
- **H01-Step4:** K3 adds AC (conflict: unrelated to BE).  

**Conclusion:**  
Use the inspection pair’s track for edits when the relationship is disconnected or indirect. Unexplained edits (e.g., Step 1) suggest further testing is needed.
