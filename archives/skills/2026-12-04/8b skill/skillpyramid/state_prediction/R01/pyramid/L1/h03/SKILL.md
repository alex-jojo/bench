---
name: state-prediction-r01-h03
description: |
  Skill: Track Relationship Classification Based on Initial State with Reuse
---

### Skill: Track Relationship Classification Based on Initial State

**Supported Rules:**
1. **K2 (CD)**: In the initial state with tracks `["AC", "BC", "BD", "CD"]`, the stations C and D are **directly connected** via the CD track. This is confirmed by the presence of the CD track in the initial configuration.
2. **K1 (AB)**: Stations A and B are **indirectly connected** through station C (A–C–B). The direct track AB is absent, but a route exists via C.
3. **K3 (BE)**: Stations B and E are **disconnected**. The track BE is absent, and no other routes connect B to E in the initial state.

**Applicability:**
- These rules apply to the initial state described in the trajectory (before any button presses). They are derived from the explicit track configuration and the definition of indirect/disconnected relationships.
- The rules assume the initial state is unchanged and that the inspection_pairs map to the specified tracks.

**Unresolved Cases:**
- The trajectory's steps (e.g., pressing K2 removing CD) may conflict with the initial state, but the initial configuration is explicitly given. Thus, the skill focuses on the initial state and does not infer button effects beyond the provided data.
- Other track configurations or button interactions are not ruled out but are not part of the current analysis. 

**Evidence:**
- Trajectory H03 confirms the initial track set and the relationships derived from it. The terminal reward (1) indicates the goal was achieved, but this does not affect the classification of the initial state.

## Workflow
[reuse skill: track-toggle-classification | when: initial state | provides: classification]
1. **Classify Relationships**: Use the track-toggle-classification skill to determine the relationship (direct, indirect, disconnected) between stations in the inspection pair based on the initial track configuration.
2. **Apply Rules**: Derive classifications from the initial state's track presence/absence and connectivity paths.

## Verification
- Confirm the classification aligns with the initial map state and inspection_pairs.
- Validate that the skill does not apply toggle actions, as it focuses solely on pre-press state analysis.

## Constraints / Guardrails
- Only analyzes the initial state; does not simulate button presses.
- Relies on the track-toggle-classification skill to handle track presence checks and classification logic.
- Assumes the initial track configuration is fixed and unmodified.
