---
name: state-prediction-r01-h19
description: |
  Applies button toggle rules using a reusable track connectivity checker
---

### Skill Output

**Supported Rules:**
- **K1 (AB):** Toggles the direct track between A and B. If absent, pressing K1 adds it; if present, removes it. 
- **K2 (CD):** Toggles the direct track between C and D. If absent, pressing K2 adds it; if present, removes it. 
- **K3 (BE):** Toggles the direct track between B and E. If absent, pressing K3 adds it; if present, removes it. 

**Applicability:**
- **K1 (AB):** [reuse skill: track-presence-and-connectivity-checker | when: pre-press evaluation | provides: direct/indirect/disconnected classification] to determine initial state. 
- **K2 (CD):** Same as K1. 
- **K3 (BE):** Same as K1. 

**Unresolved Cases:**
- **K2 (CD):** The trajectory shows CD remains present after pressing K2 in the first step, suggesting possible edge cases or untested interactions. 

**Workflow:**
1. [reuse skill: track-presence-and-connectivity-checker | when: pre-press evaluation | provides: direct/indirect/disconnected classification] to classify inspection pair
2. Apply button-specific toggle rule to add/remove direct track
3. Verify post-press state matches expected trajectory

**Verification:**
- Confirm checker output matches current map state
- Validate toggle action produces expected post-press configuration

**Constraints / Guardrails:**
- Requires complete track configuration input
- Toggle rules override checker output for direct track modification
- Cannot resolve K2's anomalous behavior without additional context

**Output:**
- Updated track configuration after button press
- Post-press relationship classification (direct/indirect/disconnected)
