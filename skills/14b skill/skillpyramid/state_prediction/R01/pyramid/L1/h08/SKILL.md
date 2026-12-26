---
name: state-prediction-r01-h08
description: |
  **Skill for Trajectory H08 with Track Toggle Reuse**
---

# Skill for Trajectory H08 with Track Toggle Reuse

## Purpose
Execute track toggles for inspection pairs (AB, CD, BE) based on pre-press relationship states, delegating direct/disconnected logic to a shared atomic capability.

## When to Use
When handling button presses for K1 (AB), K2 (CD), or K3 (BE) in trajectory H08, requiring track modifications based on connectivity state.

## Inputs / Expected Context
- Current map state with all existing tracks
- Button press (K1, K2, or K3) defining the inspection pair
- Pre-press relationship state of the inspection pair (direct, indirect, disconnected)

## Workflow
- **K1 (AB):**
  - **Direct (AB present):** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove AB]  
  - **Disconnected (no path between A and B):** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add AB]  
  - **Indirect (A-B connected via D):** Remove a track connected to the indirect path (e.g., CD in step 4).  

- **K2 (CD):**
  - **Direct (CD present):** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove CD]  
  - **Disconnected (no path between C and D):** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add CD]  
  - **Indirect (C-D connected via A):** Remove a track connected to C (e.g., AC in step 3).  

- **K3 (BE):**
  - **Direct (BE present):** [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove BE]  
  - **Disconnected (no path between B and E):** [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add BE]  
  - **Indirect (B-E connected via D):** Remove a track connected to E (e.g., DE in step 2).  

## Verification
- Confirm track removal/addition for direct/disconnected cases via the shared skill.
- Validate indirect path modifications follow per-button rules.

## Constraints / Guardrails
- Direct/disconnected edits are strictly handled by the shared skill.
- Indirect modifications remain button-specific and non-standardized.

## Output
A map state with inspection pair tracks toggled (added/removed) as per relationship state, preserving all other tracks.
