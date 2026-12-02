---
name: state-prediction-q04-h18
description: |
  Adjusts color positions via key presses, delegating SPLIT case to specialized skill
---

### Provisional Skill: Color Position Adjustment via Key Presses

**Supported Rules:**
1. **BOTH_LEFT → BOTH_RIGHT**: Pressing a key with a color that has both cards in the first three positions (BOTH_LEFT) moves them to the last three positions (BOTH_RIGHT).
2. **BOTH_RIGHT → BOTH_LEFT**: Pressing a key with a color that has both cards in the last three positions (BOTH_RIGHT) moves them to the first three positions (BOTH_LEFT).

**Applicability:**
- These rules apply when the key's color has two cards in the queue. The effect depends on their initial positions (BOTH_LEFT, BOTH_RIGHT).
- The skill delegates SPLIT case handling to `split-case-right-to-left`.

**Unresolved Cases:**
- **BOTH_RIGHT → BOTH_LEFT** has not been explicitly tested in this trajectory.
- **K3 (B)** in step 2 (SPLIT positions) resulted in no visible change to the B cards, but other cards shifted. This could indicate an alternative effect or unobserved rule for B. However, the terminal reward confirms the goal was achieved, so this step may not invalidate the skill.

**Citations:**
- Trajectory **H18** demonstrates the effectiveness of the rules for **K2** and **K1**. The **K3** case remains an untested possibility.

## Workflow
1. Identify the inspected color based on the pressed key (K1=R, K2=G, K3=B).
2. For **BOTH_LEFT** or **BOTH_RIGHT** configurations:
   - Execute direct reversal of card positions (BOTH_LEFT → BOTH_RIGHT or vice versa).
3. For **SPLIT** configurations:
   ```text
   [reuse skill: split-case-right-to-left | when: SPLIT | provides: right card relocation]
   ```
   - Trigger the specialized skill to move the right card of the inspected color to the left half.

## Verification
- Check that **BOTH_LEFT → BOTH_RIGHT** or **BOTH_RIGHT → BOTH_LEFT** transformations occur for non-SPLIT cases.
- Confirm that **SPLIT** cases invoke the specialized skill and result in the right card being relocated to the left half.

## Constraints / Guardrails
- Only applicable to **BOTH_LEFT**, **BOTH_RIGHT**, and **SPLIT** configurations.
- Assumes consistent behavior across keys and colors as observed in trajectories.
- Delegates **SPLIT** case handling to `split-case-right-to-left` to maintain atomicity.

## Output
- A queue where **BOTH_LEFT**/**BOTH_RIGHT** cards are reversed in position, and **SPLIT** cases have their right card relocated to the left half via specialized handling.
