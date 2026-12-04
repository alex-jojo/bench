---
name: state-prediction-r03-h20
description: |
  **Skill:**
---

Use [reuse skill: button-toggle-state-dependent-track | when: button press (K1/K2/K3) | provides: state-dependent track toggle]

# State Prediction with Shared Track Toggle

## Purpose
Predict track modifications resulting from button presses (K1, K2, K3) by leveraging a shared state-dependent toggle mechanism.

## When to Use
When analyzing button presses (K1, K2, K3) in trajectory H20, particularly for K2's confirmed CD toggle behavior and K1's unresolved effects.

## Inputs / Expected Context
- Current track map state (presence/absence of tracks)
- Pre-press relationship classification (direct/indirect/disconnected) for the inspection pair
- Button press action (K1, K2, K3)

## Workflow
1. Identify the inspection pair assigned to the pressed button (K1→AB, K2→CD, K3→BE)
2. Classify the pre-press relationship between the pair's stations (direct/indirect/disconnected)
3. [reuse skill: button-toggle-state-dependent-track | when: button press | provides: state-dependent track toggle]
4. Record the resulting track modification (addition/removal) based on the shared toggle logic

## Verification
- Confirm K2's CD toggle behavior aligns with the shared skill's direct relationship rule
- Note that K1's effects remain unverified due to inconsistent observations (e.g., BD removal in step 1)
- Validate that the shared skill handles state-dependent logic for all buttons

## Constraints / Guardrails
- K1's behavior remains unconfirmed and requires further testing
- The shared skill's constraints apply (track must connect to inspection pair stations)
- No assumptions about untested button-state combinations

## Output
Track modification prediction for K2 (CD toggle when direct) and unresolved K1 behavior notes
