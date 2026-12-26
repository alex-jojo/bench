---
name: state-prediction-r06-h12
description: |
  Provisional Skill for Trajectory H12
---

### Provisional Skill for Trajectory H12

**Supported Rules:**
- **K3 (BE):** [reuse skill: k3-be-relationship-edit | when: K3 pressed | provides: modify BE track based on B-E relationship state]  
  - *Evidence:* Step 2 of H12: BE was direct (track present) → removed BE.  

- **K1 (AB):** If the inspection pair (AB) has a *disconnected* relationship (no route exists), **add track AB**.  
  - *Evidence:* Step 4 of H12: AB was disconnected → added AB.  

**Unresolved Cases:**
- **K1 (AB):** When the relationship is *indirect* (e.g., Step 1 of H12: AB connected via E), the action added **CD** (K2’s inspection pair). This is untested and inconsistent with the above rule.  
- **K2 (CD):** When the relationship is *direct* (CD present in Step 3 of H12), the action added **BC** (not CD or any inspection pair). This is unresolved.  
- **K1 (AB):** When the relationship is *direct* (Step 5 of H12: AB present), the action removed **AE** (not AB). This contradicts the rule for disconnected cases and is untested.  

**Conclusion:**  
The K3 (BE) rule is now implemented as a shared reusable capability via `k3-be-relationship-edit`. Other confirmed rules remain unchanged. Future tasks should prioritize testing K1’s behavior on indirect relationships and K2’s actions on direct relationships.  

**Trajectory Cited:** H12 (Steps 1–5).
