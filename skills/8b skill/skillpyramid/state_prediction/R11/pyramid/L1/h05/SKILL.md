---
name: state-prediction-r11-h05
description: |
  Determines pre-press relationships for inspection pairs and applies button effects to predict track map changes.
---

# Skill: Button Effects and Pre-Press Relationships  
**Applicability**:  
- **K1 (AB)**: Removes the track **AB**. Before pressing, the relationship between A and B is **direct** (track exists).  
- **K2 (CD)**: Removes the track **CD**. Before pressing, the relationship between C and D is **direct** (track exists).  
- **K3 (BE)**: Adds the track **AE** (not BE). Before pressing, the relationship between B and E is **disconnected** (no direct or indirect path).  

**Unresolved Cases**:  
- **K3's inspection pair (BE)**: The button's effect (adding AE) does not align with the inspection pair (BE). This suggests the inspection pair may not directly map to the track edited, or the button's effect depends on contextual state (e.g., AE is added when BE is absent).  

**Evidence**:  
- **Trajectory H05**:  
  - Pressing **K1** removes AB (initial state has AB).  
  - Pressing **K2** removes CD (initial state has CD).  
  - Pressing **K3** adds AE (before step 4, AE is absent; after, it is present).  
  - Pre-press for K3: BE is absent, and no indirect path exists (B is connected to A/C/D, E is connected to C).  

**Rule Table**:  
| Button | Edit Action       | Target Track | Pre-Press Relationship |  
|--------|-------------------|--------------|------------------------|  
| K1     | Remove            | AB           | Direct                 |  
| K2     | Remove            | CD           | Direct                 |  
| K3     | Add               | AE           | Disconnected           |  

**Notes**:  
- The inspection pair (e.g., BE for K3) does not directly correspond to the track edited (AE). This may indicate a mapping discrepancy or contextual dependency.  
- The skill assumes consistent button behavior across states, as per the problem's stated rules.  
- Uses [reuse skill: track-relationship-classifier | when: pre-press classification | provides: direct/indirect/disconnected] to determine relationships.  

## Workflow  
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: pre-press classification | provides: direct/indirect/disconnected] to determine the pre-press relationship for the inspection pair.  
2. **Apply Button Effect**: Based on the button's action (add/remove) and target track, update the map state.  
3. **Validate Outcome**: Confirm the edit aligns with the inspection pair's relationship classification.  

## Inputs / Expected Context  
- Current track configuration (explicit tracks present).  
- Inspection pair (e.g., "AB", "CD", "BE").  
- Map state (stations and existing tracks).  

## Verification  
- Confirm classification matches the current map state.  
- Validate that indirect paths are detected when stations are connected through other tracks.  

## Constraints / Guardrails  
- Only evaluates the current map state; does not modify tracks.  
- Assumes undirected tracks (AB = BA).  
- Does not account for future track changes (only pre-press state).  

## Output  
- "direct" if the inspection pair's track exists.  
- "indirect" if stations are connected via other tracks but the direct track is absent.  
- "disconnected" if no path exists between the stations.

[reuse skill: track-relationship-classifier | when: pre-press classification | provides: direct/indirect/disconnected]
