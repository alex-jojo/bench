---
name: state-prediction-r09-h13
description: |
  Skill Output
---

### Skill Output

**Skill: Toggle Track for K1 (AB) Based on Pre-Press Relationship**  
- **Rule**: Pressing **K1** toggles the **AB** track. If AB is absent, it adds AB; if present, it removes AB.  
- **Applicability**: When the inspection pair is **AB** (K1), the edit always targets the **AB** track.  
- **Observation**: In **trajectory H13**, the initial map had **AC, AD, BC, CD**, making AB **indirect** (connected via C). Pressing K1 added AB, transitioning the relationship to **direct**. Later, pressing K1 again removed AB, reverting to **indirect**.  
- **Unresolved**: If AB is **disconnected** (no path), the toggle behavior may differ, but evidence from H13 only supports toggle logic for indirect/direct transitions.  

**Key Insight**: The inspection pair **AB** (K1) always edits the **AB** track. Pre-press classification of AB’s relationship (direct/indirect/disconnected) determines the edit’s effect. Trajectory H13 confirms toggle behavior for indirect → direct and direct → indirect transitions.
