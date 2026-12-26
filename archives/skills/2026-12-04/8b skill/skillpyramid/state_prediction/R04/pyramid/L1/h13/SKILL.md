---
name: state-prediction-r04-h13
description: |
  Skill: Button Press Toggles Associated Track with Relationship Classification
---

### Skill: Button Press Toggles Associated Track with Relationship Classification  
**Applicability**:  
- Pressing a button toggles the presence of the track associated with it (add if absent, remove if present).  
- This rule is supported by the trajectory steps where pressing K1 (AB), K2 (CD), or K3 (BE) alters the map as expected (e.g., adding AB, CD, BE when absent, and removing them when present).  

**Classification Rule**:  
- **Direct**: The assigned pair has a direct track (present) before the press.  
- **Indirect**: The assigned pair has no direct track but is connected via other tracks before the press.  
- **Disconnected**: The assigned pair has no direct or indirect path before the press.  

**Unresolved Cases**:  
- The trajectory shows inconsistencies (e.g., K2 (CD) removing CD when it was absent), which may indicate errors in the recorded steps or untested edge cases. However, the majority of steps align with the toggle rule, making it the most plausible explanation.  

**Evidence**:  
- **Trajectory H13**: Steps 3 and 5 demonstrate K2 (CD) and K3 (BE) adding tracks when absent.  
- **Terminal Reward**: The goal is achieved within the budget, validating the effectiveness of toggling tracks to reach the desired map.  

**Example**:  
- **Before pressing K2 (CD)** in step 1: CD is absent → **Disconnected**.  
- **Before pressing K1 (AB)** in step 6: AB is absent → **Disconnected**.  
- **Before pressing K2 (CD)** in step 7: CD is present → **Direct**.  

This skill applies to all button presses in the instance, assuming the toggle behavior is consistent. Unexplained anomalies (e.g., CD removal when absent) remain untested possibilities.

## Workflow
1. [reuse skill: track-relationship-classifier | when: before pressing a button | provides: direct/indirect/disconnected classification]
2. Use classification result to determine track state and connectivity
3. Toggle the track associated with the button (add if absent, remove if present)
4. Update map state based on the toggle operation

## Verification
- Confirm classification matches track presence/absence and connectivity
- Validate toggle operation alters the map as expected
- Ensure classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present)

## Constraints / Guardrails
- Classification is based solely on the map state **before** the button press
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B)
- Disconnected states occur when no direct or indirect path exists
- Does not account for button effects (toggling) or future state changes
