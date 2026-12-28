---
name: state-prediction-r12-h10
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**
- **K1 (AB):** When the relationship between A and B is **disconnected**, the button adds a track **AE**.
- **K2 (CD):** When the relationship between C and D is **direct**, the button removes the track **CD**.
- **K3 (BE):** When the relationship between B and E is **indirect**, the button adds a track **BD**.

**Applicability:**
- **K1 (AB):** Before the press, A and B are disconnected (no direct track). The action adds **AE** to connect A to E, indirectly improving connectivity.
- **K2 (CD):** Before the press, C and D are directly connected. The action removes **CD**, likely to reconfigure the network toward the goal.
- **K3 (BE):** Before the press, B and E are indirectly connected via A. The action adds **BD** to create a direct path between B and D, aiding in achieving the goal.

**Unresolved Cases:**
- The action for **K3 (BE)** adds **BD** instead of **BE**, which contradicts the expected direct track. This suggests the button's edit may target tracks not directly related to the inspection pair, possibly due to the map's state or a rule not explicitly stated.

**Trajectory Evidence:**
- **H10:** The sequence of steps confirms that:
  - Pressing **K1** adds **AE** (disconnected → add).
  - Pressing **K2** removes **CD** (direct → remove).
  - Pressing **K3** adds **BD** (indirect → add).
  - The final state matches the goal **AD, AE, BD**, achieving the reward of 1.

**Conclusion:**
The button actions align with the inspection pairs' relationships, but the edit for **K3** deviates from the direct track, indicating an untested possibility that the action may target tracks beyond the inspection pair's stations. This highlights the need for further rules to clarify the edit's target in such cases.

---

# state-prediction-r12-h10

## Purpose
Applies track edits to achieve desired connectivity based on the pre-press relationship of inspection pairs.

## When to Use
When a button press requires adjusting track connectivity based on the current state of the inspection pair's relationship.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Determine the pre-press relationship of the inspection pair (direct/indirect/disconnected).
[reuse skill: button-press-track-edit | when: pre-press relationship determined | provides: track edit based on relationship]
2. Update the track map state with the applied track edit.

## Verification
Check if the track map state reflects the desired connectivity after the edit based on the pre-press relationship.

## Constraints / Guardrails
- Edits must be based solely on the pre-press relationship of the inspection pair.
- No additional factors (e.g., other tracks) should influence the edit decision.
- The edit must target a track that directly or indirectly connects the inspection pair stations.

## Output
Modified track map state with the applied track edit based on the pre-press relationship of the inspection pair.
