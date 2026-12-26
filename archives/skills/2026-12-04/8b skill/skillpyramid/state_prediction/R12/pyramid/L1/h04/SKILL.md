---
name: state-prediction-r12-h04
description: |
  Skill: Button Press Effect on Track Relationships with Reuse
---

## Skill: Button Press Effect on Track Relationships with Reuse

**Rules:**
- **Button Press Action:** Pressing a button toggles the existence of the track corresponding to its assigned pair (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE).
- **Relationship Classification:** 
  - **Direct:** A direct track exists between the pair.
  - **Indirect:** No direct track, but a route exists through other stations.
  - **Disconnected:** No route connects the pair.

**Applicability:**
- The rule applies to all button presses in the instance. The inspection_pairs mapping defines the track toggled by each button.
- The initial map state determines the baseline for classification. For example, in the initial state, K1 (AB) is disconnected, K2 (CD) is direct, and K3 (BE) is disconnected.

**Unresolved Cases:**
- **Trajectory Inconsistencies:** The provided trajectory (e.g., K1 toggling AE instead of AB) may contain errors or ambiguities. This does not invalidate the rule but highlights potential discrepancies in recorded steps.
- **Indirect Routes:** The presence of indirect routes (e.g., A–C–D–B via CD and CE) could alter classifications, but the initial state does not include such routes for K1 or K3.

**Workflow:**
1. **Determine Initial State:** [reuse skill: track-relationship-checker | when: initial map state | provides: station relationship classification] to classify the inspection pair's relationship.
2. **Apply Button Press:** Toggle the track for the pressed button's inspection pair.
3. **Post-Press Evaluation:** [reuse skill: track-relationship-checker | when: updated map state | provides: station relationship classification] to assess new relationships.

**Verification:**
- Confirm the classification matches the current map state and inspection pair.
- Validate that indirect paths are evaluated through all possible intermediate stations.

**Constraints / Guardrails:**
- Assumes tracks are undirected (AB = BA).
- Requires a complete and accurate map state for reliable classification.
- Delegates relationship logic to [reuse skill: track-relationship-checker] to ensure consistency.
- Assumes button press effects are applied before post-press evaluation.

**Output:**
- "direct", "indirect", or "disconnected" based on track presence and connectivity.
