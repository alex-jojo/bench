---
name: state-prediction-r04-h17
description: |
  Skill: Track Toggle via Inspection Pairs with Relationship Classification
---

### Skill: Track Toggle via Inspection Pairs with Relationship Classification  
**Rule**: Pressing a button toggles the track between the two stations in its inspection pair. Before pressing, the relationship between the pair is classified using the track-relationship-classifier.  

**Applicability**: This rule applies when the button's inspection pair is explicitly defined (e.g., K1: AB, K2: CD, K3: BE). Each press adds or removes the track for its assigned pair, unaffected by other tracks.  

**Unresolved Cases**:  
- If multiple tracks connect the same pair (e.g., AB via AC and BC), the toggle behavior remains consistent (only the direct track is modified).  
- Connectivity between non-pair stations (e.g., A and C via AC) is not directly influenced by the button's action.  

**Evidence**:  
- In trajectory H17, pressing **K3 (BE)** removed BE (direct → disconnected).  
- Pressing **K1 (AB)** added AB (disconnected → direct).  
- Pressing **K2 (CD)** toggled CD (disconnected → direct, then direct → disconnected).  
- The terminal reward (0) indicates the goal (AB, AC, BC, DE) was not achieved within the budget, but the skill remains valid for individual steps.  

**Note**: This skill assumes the button's effect is deterministic and isolated to its inspection pair, as per the problem constraints.  

## Workflow
1. [reuse skill: track-relationship-classifier | when: before button press | provides: current relationship]
2. Toggle the track between the inspection pair (add if absent, remove if present).  

## Verification
- Confirm track presence/absence matches inspection_pairs
- Validate connectivity using existing tracks (e.g., A-B via C-D-E)
- Ensure classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present)

## Constraints / Guardrails
- Classification is based solely on the map state **before** the button press
- Indirect paths require at least one alternative route (e.g., A-D-E-B for A-B)
- Disconnected states occur when no direct or indirect path exists
- Does not account for button effects (toggling) or future state changes
