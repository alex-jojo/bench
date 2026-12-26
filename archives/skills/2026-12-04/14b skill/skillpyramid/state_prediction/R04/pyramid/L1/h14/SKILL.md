---
name: state-prediction-r04-h14
description: |
  Provisional Skill for Button Actions with Shared Toggle Mechanism
---

### Provisional Skill for Button Actions

**Observed Rules:**
1. **K2 (CD)**: Pressing K2 triggers the shared track toggle mechanism for CD.  
   - *Evidence*: In trajectory H14, pressing K2 added CD when disconnected (tracks: AD).

2. **K3 (BE)**:  
   - Pressing K3 triggers the shared track toggle mechanism for BE.  
   - *Exception*: When BE is disconnected, this skill adds DE instead of BE.  
     - *Evidence*: In H14 step 3, pressing K3 added DE when BE was disconnected.

3. **K1 (AB)**:  
   - Pressing K1 triggers the shared track toggle mechanism for AB.  
   - *Exception*: When AB is disconnected, this skill removes AD instead of toggling AB.  
     - *Evidence*: In H14 step 4, pressing K1 removed AD when AB was disconnected.

**Unresolved Cases:**
- The effect of K3 when BE is **indirect** (e.g., connected via other stations) is untested.  
- The mechanism for K3 adding DE (not BE) when BE is disconnected remains unexplained and may require further data.

**Applicability:**  
These rules apply to the observed trajectory H14. Other button interactions (e.g., K1 when AB is direct) are untested and require additional evidence.

## Workflow
1. If the button is K1 and the relationship is disconnected, remove AD.
2. Else if the button is K3 and the relationship is disconnected, add DE.
3. Else, [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track between inspection pair based on pre-press relationship]

## Constraints / Guardrails
- Exceptions for K1 and K3 (removing AD, adding DE) override the shared toggle mechanism when conditions are met.
- The shared skill does not handle secondary track modifications or untested scenarios.
- The relationship classification must be accurate for exception checks.
