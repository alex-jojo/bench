---
name: state-prediction-q09-h02
description: |
  Skill for Instance Q09 with K3 Green Split optimization
---

# Skill for Instance Q09

## Purpose
Predict and execute card rearrangement actions for Instance Q09 based on color inspection rules and queue state.

## When to Use
Triggered during Instance Q09 execution when:
- A key press (K1, K2, K3) is required based on color inspection
- Queue state matches supported branch conditions

## Inputs / Expected Context
- Six distinct card queue with known color distribution
- Inspection colors mapped to keys (K1: R, K2: B, K3: G)
- Task state tracking for step-by-step verification

## Workflow
1. For **K1 (R) - BOTH_LEFT**:
   - Swap positions 3 and 6 when both red cards are in positions 1–3
   *Evidence*: Step 2 of H02: [G57, R16, R43, B32, B23, G30] → [G57, R16, G30, B32, B23, R43]

2. For **K2 (B) - SPLIT**:
   - Move left blue to position 5, right blue to position 4, and shift G57 to position 1
   *Evidence*: Step 1 of H02: [B23, R16, R43, B32, G57, G30] → [G57, R16, R43, B32, B23, G30]

3. For **K3 (G) - SPLIT**:
   [reuse skill: k3-green-split-rearrangement | when: K3 (Green) in SPLIT branch | provides: Move left green to 4 and right green to 6]
   *Evidence*: Final step of H02: [B32, G57, B23, R43, G30, R16] → [B32, G57, R43, G30, R16, B23]

## Verification
- Confirm queue state matches expected transformations for each supported rule
- Validate that only the specified positions are modified per rule
- Ensure no unintended side effects on other card positions

## Constraints / Guardrails
- Only apply supported rules for confirmed branch conditions
- Avoid assumptions for unresolved cases (K1 SPLIT, K3 BOTH_LEFT/RIGHT)
- Requires exactly two cards of each color in the queue

## Output
Queue state after executing the appropriate rearrangement action based on key press and branch condition
