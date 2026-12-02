---
name: state-prediction-r04-h06
description: |
  Skill Output with track relationship classification integration
---

### Skill Output

**Skill:**  
When pressing **K3**, the track **DE** is added; pressing **K3** again adds **AC**. Pressing **K1** adds **CE**, and pressing **K2** removes **CD**. These effects are consistent across the trajectory, though they do not align with the inspection_pairs mapping (K3: BE, K1: AB, K2: CD). This suggests the button actions may implicitly affect indirect tracks or have non-linear relationships, but the direct track additions/removals are deterministic per button press.  

**Applicability:**  
This skill applies to the specific trajectory provided (H06), where the button presses achieved the goal by adding **DE**, **AC**, **CE**, and removing **CD**. It does not generalize to other states or button pairings.  

**Unresolved Cases:**  
- The inspection_pairs (e.g., K3: BE) do not match the observed track changes (e.g., DE, AC), implying either an error in the trajectory data or a hidden rule where button actions indirectly influence tracks not explicitly stated in the inspection_pairs.  
- The relationship between button presses and track additions/removals remains ambiguous, as the same button may toggle different tracks in different contexts.  

**Citations:**  
- Trajectory H06: Steps 1–4 show K3 adds DE → AC, K1 adds CE, K2 removes CD.  
- Observations establish that button actions are deterministic but do not align with the provided inspection_pairs.  

**Note:** This skill is limited to the given instance and does not infer general rules for other scenarios.

# Track Relationship Classifier Integration

## Purpose
Determines the relationship between station pairs (direct, indirect, or disconnected) before applying button actions, using the track-relationship-classifier skill.

## When to Use
- Before pressing a button to evaluate the relationship of its assigned pair
- When analyzing connectivity between stations in the current map state

## Inputs / Expected Context
- Current track configuration (presence/absence of tracks)
- Inspection_pairs mapping (button → station pair)
- Map topology (station connections via tracks)
[reuse skill: track-relationship-classifier | when: pre-button-press | provides: direct/indirect/disconnected classification]

## Workflow
1. **Classify Relationship**: Use the track-relationship-classifier to determine the current relationship (direct, indirect, disconnected) between the button's assigned pair based on the map state.
2. **Apply Button Action**: Execute the button press (e.g., K3 adds DE, K1 adds CE, K2 removes CD) as per the trajectory.
3. **Verify Outcome**: Confirm the track changes align with the inspection_pairs and trajectory data.

## Verification
- Confirm track presence/absence matches inspection_pairs
- Validate connectivity using existing tracks (e.g., A-B via C-D-E)
- Ensure classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present)

## Constraints / Guardrails
- Classification is based solely on the map state **before** the button press
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B)
- Disconnected states occur when no direct or indirect path exists
- Does not account for button effects (toggling) or future state changes

## Output
- **direct**: Track exists between assigned pair
- **indirect**: No direct track but stations are connected via other tracks
- **disconnected**: No direct or indirect path exists
