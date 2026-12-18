---
name: state-prediction-r05-h02
description: |
  Skill: Button Toggle Rule for Inspection Pairs (Subset of h01)
---

[reuse skill: state-prediction-r05-h01 | when: inspection pair relationship is direct/disconnected | provides: toggle track between stations]

### Skill: Button Toggle Rule for Inspection Pairs (Subset of h01)

**Purpose**  
Applies the foundational toggle rule from h01 to specific inspection pairs (AB, CD, BE).  

**When to Use**  
- When pressing **K1 (AB)**, **K2 (CD)**, or **K3 (BE)**.  
- When the pre-press relationship between the inspection pair is **direct** (track exists) or **disconnected** (track absent).  

**Inputs / Expected Context**  
- Current map state with tracks.  
- Inspection pair (AB, CD, BE) and its pre-press relationship (direct/disconnected).  

**Workflow**  
[reuse skill: state-prediction-r05-h01 | when: inspection pair relationship is direct/disconnected | provides: toggle track between stations]  

**Verification**  
- Confirm the track's presence/absence matches the pre-press relationship classification.  
- Ensure the toggle action aligns with h01's toggle rule.  

**Constraints / Guardrails**  
- Only applies to the inspection pairs AB, CD, BE.  
- Assumes the same button and relationship always select the same edit (per h01).  

**Output**  
- Updated map state with the inspection pair's track toggled.
