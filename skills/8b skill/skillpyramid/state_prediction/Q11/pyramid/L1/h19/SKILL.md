---
name: state-prediction-q11-h19
description: |
  Skill leveraging color-position-swap for card movement rules across color-key mappings
---

### Skill:  
**Rule 1 (K1 - Red):** [reuse skill: color-position-swap | when: K1/R | provides: move red cards between halves]  
**Rule 2 (K2 - Green):** [reuse skill: color-position-swap | when: K2/G | provides: move green cards between halves]  
**Rule 3 (K3 - Blue):** [reuse skill: color-position-swap | when: K3/B | provides: move blue cards between halves]  

**Workflow**  
Delegate card movement logic to the shared `color-position-swap` skill based on the key's color and the current position state of its cards (BOTH_LEFT, BOTH_RIGHT, SPLIT). The shared skill handles the specific rearrangement rules for each state.

**Verification**  
Confirm that card positions align with the expected movement patterns defined in `color-position-swap` for the detected color and position state.

**Constraints / Guardrails**  
- Only applies to K1/R, K2/G, K3/B color-key mappings.  
- Requires exactly two cards of the assigned color in the queue.  
- Position states must be explicitly determined before invoking the shared skill.  
- Does not handle overlapping or simultaneous moves between keys.
