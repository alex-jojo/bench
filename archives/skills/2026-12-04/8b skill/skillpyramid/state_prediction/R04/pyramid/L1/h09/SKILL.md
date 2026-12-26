---
name: state-prediction-r04-h09
description: |
  Evaluates K3 (BE) toggle effects using track relationship classification
---

### Skill:  
**Button K3 (BE) toggles the BE track.**  
- **Applicability:** When pressed, K3 adds the BE track if absent, or removes it if present.  
- **Observations:**  
  - In the initial state (`["AD","AE","BD","BE"]`), BE is present, so pressing K3 removes it (first step).  
  - Pressing K3 again adds BE back (second step).  
  - However, the trajectory's second step after pressing K3 shows BE absent, suggesting a possible discrepancy. This could indicate an error in the trajectory data or an untested edge case (e.g., simultaneous track modifications).  
- **Unresolved Case:** The trajectory's second step contradicts the expected toggle behavior, but the terminal reward (success) implies the steps are valid. This could reflect an untested interaction (e.g., other buttons affecting tracks indirectly).  

### Classification of Assigned Pairs (Before Any Press):  
- **K1 (AB):** *Indirect* — A and B are connected via D or E.  
- **K2 (CD):** *Disconnected* — No track exists between C and D, and no indirect route.  
- **K3 (BE):** *Direct* — BE track is present.  

# State Prediction R04 H09

## Purpose
Evaluates the effect of pressing button K3 (BE) by analyzing track connectivity before the toggle, using a dedicated classification helper.

## When to Use
- When assessing the impact of K3 button presses on track connectivity
- Before modifying the BE track to predict connectivity changes

## Inputs / Expected Context
- Current track configuration (presence/absence of tracks)
- Inspection_pairs mapping (button → station pair)
- Map topology (station connections via tracks)

## Workflow
1. [reuse skill: track-relationship-classifier | when: before pressing K3 | provides: classification of station pairs]
2. **Check Track Presence**: If BE track exists → classify as **direct**
3. **Check Indirect Path**: If BE track is absent, determine if stations are connected via other tracks:
   - **Indirect** if a route exists through other stations
   - **Disconnected** if no route exists
4. **Toggle Track**: Apply K3 action (add/remove BE track)
5. **Verify Effects**: Confirm track state changes match expected toggle behavior

## Verification
- Confirm classification aligns with track-relationship-classifier outputs
- Validate toggle behavior matches expected track state changes
- Ensure edge cases (e.g., conflicting modifications) are handled appropriately

## Constraints / Guardrails
- Classification is based solely on the map state **before** the button press
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B)
- Disconnected states occur when no direct or indirect path exists
- Does not account for button effects (toggling) or future state changes

## Output
- **direct**: Track exists between assigned pair
- **indirect**: No direct track but stations are connected via other tracks
- **disconnected**: No direct or indirect path exists
- Updated track configuration after K3 toggle
