---
name: state-prediction-r12-h13
description: |
  Skill: Button Press Effects on Track Map with CD Toggle Reuse
---

# Button Press Effects on Track Map with CD Toggle Reuse

## Purpose
Determine track map changes from button presses (K1, K3) and delegate CD toggle logic to a shared atomic skill.

## When to Use
When button K1 (AB inspection pair) or K3 (BE inspection pair) is pressed, or when K2 (CD inspection pair) requires toggling based on connectivity.

## Inputs / Expected Context
- Current track map state
- Pre-press relationship status of inspection pair (direct, indirect, or disconnected)

## Workflow
1. For **K1 (AB inspection pair):**
   - **Disconnected (A-B):** Adds **AE** to indirectly connect A-B via E.
   - **Indirect (A-B via E):** Adds **AB** to make the connection direct.
   - **Direct (AB exists):** Removes **BE** to eliminate redundancy.

2. For **K3 (BE inspection pair):**
   - **Direct (BE exists):** Adds **AD** to strengthen A's connectivity.
   - **Indirect or Disconnected:** (Unresolved in H13; requires further testing.)

3. For **K2 (CD inspection pair):**
   ```text
   [reuse skill: toggle-cd-track | when: K2 pressed | provides: toggle CD track based on pre-press relationship]
   ```

## Verification
- Confirm track changes for K1 and K3 match observed rules in H13.
- Confirm CD track toggles correctly via `toggle-cd-track` when K2 is pressed.

## Constraints / Guardrails
- K1/K3 rules apply only to their respective inspection pairs.
- K2 logic is delegated to `toggle-cd-track`; no local implementation.

## Output
- Modified track map reflecting button press effects for K1, K3, and K2 (via reuse).
