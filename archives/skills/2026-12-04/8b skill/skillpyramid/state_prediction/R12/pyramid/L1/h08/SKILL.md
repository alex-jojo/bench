---
name: state-prediction-r12-h08
description: |
  Skill: Button Press Effects on Track Toggling with Relationship Checks
---

### Skill: Button Press Effects on Track Toggling with Relationship Checks  
**Rule**: Pressing a button toggles the track between the two stations specified in `inspection_pairs`. Before applying the toggle, the current relationship (direct/indirect/disconnected) is evaluated using the track-relationship-checker.  

**Applicability**: This rule applies to all button presses in this instance.  

**Observations**:  
- **Trajectory H08**:  
  - Pressing `K2` (CD) removes the CD track from the initial map.  
  - Pressing `K3` (BE) toggles the BE track (present → absent or vice versa).  
- **Discrepancy**: In step 2 of H08, pressing `K3` (BE) results in the addition of the AD track, which is not in `inspection_pairs`. This suggests an untested possibility that button presses might indirectly affect other tracks, but the evidence rules out this as a general rule.  

**Unresolved Cases**:  
- If the track between the inspected pair is absent, pressing the button adds it.  
- If the track is present, pressing the button removes it.  
- **Exception**: Trajectory H08 shows an inconsistency where pressing `K3` (BE) appears to add AD, but this may be a data error or an unobserved edge case.  

**Citation**: Trajectory H08 demonstrates the toggle effect for `K2` (CD) and `K3` (BE), but the AD addition in step 2 remains unexplained.  

## Workflow  
1. [reuse skill: track-relationship-checker | when: assessing current relationship | provides: direct/indirect/disconnected classification]  
2. Pressing a button toggles the track between the two stations specified in `inspection_pairs`.  

## Inputs / Expected Context  
- Current map state (set of existing tracks)  
- Inspection pair (e.g., "AB", "CD", "BE")  

## Verification  
- Confirm the classification matches the current map state and inspection pair.  
- Validate that toggle effects align with the relationship check results.  

## Constraints / Guardrails  
- Assumes tracks are undirected (AB = BA).  
- Requires a complete and accurate map state for reliable classification.  
- Does not account for indirect effects beyond the inspection pair.  

## Output  
- Updated map state after applying the toggle effect
