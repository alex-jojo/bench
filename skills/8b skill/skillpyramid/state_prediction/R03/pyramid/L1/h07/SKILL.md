---
name: state-prediction-r03-h07
description: |
  Determines pre-press relationships using track-presence-check for classification
---

### Skill: Button Action Rules and Relationship Classification

**Supported Rules:**
- **K1 (AB):** Toggles the track AB. If AB is present, pressing K1 removes it; if absent, it adds it.  
  - *Applicability:* Observed in step 5, where pressing K1 removed AB.  
  - *Unresolved:* No evidence of K1 affecting other tracks.  

- **K2 (CD):** Toggles the track CD. If CD is absent, pressing K2 adds it; if present, it removes it.  
  - *Applicability:* Observed in step 3, where pressing K2 added CD.  
  - *Unresolved:* Step 6 shows K2 adding AE, suggesting potential inconsistency.  

- **K3 (BE):** Toggles the track BE. If BE is present, pressing K3 removes it; if absent, it adds it.  
  - *Applicability:* Observed in step 1, where pressing K3 removed BE.  
  - *Unresolved:* Step 2 shows K3 adding DE, conflicting with the rule.  

**Relationship Classification (Before Press):**
- **K1 (AB):** Direct (AB is present in initial map).  
- **K2 (CD):** Indirect (CD is absent in initial map; no direct track, but connected via other stations).  
- **K3 (BE):** Direct (BE is present in initial map).  

**Unresolved Cases:**
- **K2 (CD):** Step 6 shows K2 adding AE, which contradicts the rule of toggling CD. This suggests the button may target non-inspection-pair tracks, but evidence is insufficient to confirm.  
- **K3 (BE):** Step 2’s addition of DE indicates the button may affect unrelated tracks, but this is untested.  

**Evidence from Trajectory H07:**
- Pressing K3 removes BE (step 1) but adds DE (step 2), implying context-dependent effects.  
- Pressing K2 adds CD (step 3) but adds AE (step 6), suggesting inconsistent behavior.  

**Workflow Integration:**
[reuse skill: track-presence-check | when: determining initial track state | provides: direct/indirect/disconnected classification]

**Verification:**
- Confirm track presence via `track-presence-check` for inspection pairs.  
- Validate indirect paths using current track configuration.  

**Constraints / Guardrails:**
- Relies on `track-presence-check` for direct relationship determination.  
- Assumes map state accuracy; indirect paths require separate analysis.  
- Unresolved button behavior inconsistencies remain unaddressed.  

**Output:**
- **Direct**: Track exists (e.g., AB is present).  
- **Indirect**: Track absent but connected via other tracks.  
- **Disconnected**: Track absent and no alternative paths exist.
