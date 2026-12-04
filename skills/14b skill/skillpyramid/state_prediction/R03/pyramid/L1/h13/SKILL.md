---
name: state-prediction-r03-h13
description: |
  Provisional Skill for Instance H13 with state-based track toggle delegation
---

# Provisional Skill for Instance H13

## Purpose
Predict track modifications resulting from button presses (K1, K2, K3) by delegating to a shared state-dependent toggle mechanism.

## When to Use
When analyzing button presses (K1, K2, K3) that affect tracks connected to their assigned inspection pairs (AB, CD, BE), particularly when the pre-press relationship between the pair's stations is known.

## Inputs / Expected Context
- The current track map state (presence/absence of tracks).
- The pre-press relationship classification (direct, indirect, disconnected) between the inspection pair's stations.

## Workflow
1. Identify the button press (K1, K2, or K3) and its assigned inspection pair (AB, CD, or BE).
2. Determine the pre-press relationship classification between the inspection pair's stations.
3. [reuse skill: button-toggle-state-dependent-track | when: button press with known relationship | provides: track modification based on relationship state]
4. Record the resulting track modification (addition or removal) according to the shared toggle logic.

## Verification
- Confirm the shared skill's toggle logic aligns with the pre-press relationship classification.
- Validate that the track modification adheres to the rule that "the same button and relationship always select the same edit."

## Constraints / Guardrails
- Relies on the shared skill's state-dependent toggle logic for all track modifications.
- Cannot resolve inconsistencies in observed effects without additional data validation.

## Output
A track modification (addition or removal) determined by the shared state-dependent toggle mechanism.
