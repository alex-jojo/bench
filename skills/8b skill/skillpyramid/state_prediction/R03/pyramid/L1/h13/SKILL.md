---
name: state-prediction-r03-h13
description: |
  Skill: Button K3 Toggles Track BE with Track Presence Check
---

### Skill: Button K3 Toggles Track BE  
**Applicability**: When the inspection pair is **BE** (button K3), pressing the button **toggles the presence of the track BE**.  
- **If BE is present**, pressing K3 **removes** it.  
- **If BE is absent**, pressing K3 **adds** it.  

**Pre-Press Relationship**:  
- **Before the first press**, BE is **direct** (track exists).  
- **After the first press**, BE is **removed**, making the relationship **disconnected** (no direct track).  

**Observations from Trajectory H13**:  
- **Step 1**: Initial tracks include BE → direct. Pressing K3 removes BE → disconnected.  
- **Step 2**: BE is absent → pressing K3 would add it, but the after-tracks show BE is still absent (conflict). This suggests **untested cases** where the edit might not strictly toggle BE (e.g., other tracks could be affected).  

**Rule Table**:  
| Button | Inspection Pair | Edit Action         | Target Track |  
|--------|------------------|---------------------|--------------|  
| K3     | BE               | Toggle              | BE           |  

**Workflow**:  
1. [reuse skill: track-presence-check | when: BE track presence | provides: direct/indirect/disconnected]  
   - Use `track-presence-check` to determine the initial state of the BE track.  
2. If BE is **direct** (track exists):  
   - Pressing K3 **removes** BE, transitioning to **disconnected**.  
3. If BE is **disconnected** (track absent):  
   - Pressing K3 **adds** BE, transitioning to **direct**.  

**Verification**:  
- Confirm track presence/absence via `track-presence-check` before applying the toggle.  
- Validate post-press state matches expected toggle behavior.  

**Constraints / Guardrails**:  
- Relies on `track-presence-check` for accurate initial state determination.  
- Assumes no external dependencies affect BE track state during toggle.  

**Output**:  
- **Direct**: Track BE exists (via `track-presence-check`).  
- **Disconnected**: Track BE absent (via `track-presence-check`).
