---
name: state-prediction-r12-h11
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships
---

### Skill: Button Action Rules Based on Inspection Pair Relationships

**Observed Rules:**
- **K1 (AB):**  
  - If **direct** (track AB exists), **remove AB**.  
  - If **disconnected** (no path between A and B), **add AB**.  
  *Observed in H11 steps 5–6 (add AB when disconnected, remove AB when direct).*

- **K2 (CD):**  
  [reuse skill: toggle-cd-track | when: button K2 pressed | provides: toggle CD track based on pre-press relationship]

- **K3 (BE):**  
  - If **direct** (track BE exists), **add AD**.  
  - If **indirect** (B and E connected via other stations), **remove CE**.  
  *Observed in H11 steps 2 (add AD when BE is direct) and 8 (remove CE when BE is indirect).*

**Unresolved Cases:**  
- No evidence for K3 when BE is **disconnected** (no path between B and E).  
- No evidence for K1/K2 when the inspection pair is **indirect** (e.g., AB connected via other stations).  

**Applicability:**  
- Rules apply based on the **pre-press relationship** of the inspection pair.  
- Edits target **specific tracks** (e.g., AD for K3 when direct, CE for K3 when indirect).  
- K2 delegates to `toggle-cd-track` for CD relationship evaluation.

**Citations:**  
- H11: Steps 1–3 (K2), 5–6 (K1), 2 (K3), 8 (K3).
