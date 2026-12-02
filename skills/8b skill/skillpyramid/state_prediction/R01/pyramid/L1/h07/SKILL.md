---
name: state-prediction-r01-h07
description: |
  Determines station relationships using track-toggle-classification for classification and toggle logic
---

## Skill: Button Effects and Station Relationships with Track Toggle Classification

### Purpose
Determines the relationship (direct, indirect, disconnected) between stations in an inspection pair before a button press by reusing the track-toggle-classification skill.

### When to Use
- When assessing station relationships before a button press.
- When applying track toggles based on inspection pairs.

### Inputs / Expected Context
- Current map state (track presence/absence).
- Inspection pair assigned to the button (e.g., "AB", "CD", "BE").

### Workflow
1. [reuse skill: track-toggle-classification | when: inspecting station relationships | provides: direct/indirect/disconnected classification]
   - Leverages the classification and toggle logic from the shared skill to determine the relationship and update the track state.

### Verification
- Confirm the classification matches the map state before the press.
- Validate the track state aligns with the toggle action's outcome from the shared skill.

### Constraints / Guardrails
- Only affects the track specified in the inspection pair.
- Assumes consistent button-to-track mapping across states.
- Relies on the classification skill to handle indirect path analysis.

### Output
- Classification result (direct, indirect, disconnected) from the reused skill.
- Updated track state after the toggle, as determined by the shared skill.
