---
name: state-prediction-r04-h11
description: |
  Evaluates station relationships for each button's assigned pair using track connectivity analysis
---

# State Prediction R04 H11

## Purpose
Evaluates the relationship between station pairs for each button's assigned pair before track toggles, using track connectivity analysis.

## When to Use
- Before pressing a button to evaluate the relationship of its assigned pair
- When analyzing initial map state for trajectory planning

## Inputs / Expected Context
- Current track configuration (presence/absence of tracks)
- Inspection_pairs mapping (button → station pair)
- Map topology (station connections via tracks)

## Workflow
1. **Identify Assigned Pairs**: Retrieve button-to-station mappings from inspection_pairs
2. **Classify Relationships**: For each pair, use the track relationship classifier to determine:
   - [reuse skill: track-relationship-classifier | when: evaluating connectivity | provides: direct/indirect/disconnected classification]
3. **Document Results**: Record classifications for K1 (AB), K2 (CD), and K3 (BE) based on initial map state

## Verification
- Confirm classifications match expected patterns (e.g., K1: direct, K2: indirect, K3: direct)
- Validate that classifications are based solely on pre-toggling map state
- Ensure results align with trajectory examples (e.g., K2's indirect classification)

## Constraints / Guardrails
- Classification is based strictly on initial map state before any toggles
- Relies on track-relationship-classifier for connectivity analysis
- Does not account for button effects or future state changes

## Output
- **K1 (AB)**: Direct (track exists)
- **K2 (CD)**: Indirect (connected via other tracks)
- **K3 (BE)**: Direct (track exists)
