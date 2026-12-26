---
name: state-prediction-q09-h12
description: |
  Skill for Instance Q09 with K3 Green Split Rearrangement Reuse
---

# Skill for Instance Q09

## Purpose
Resolve card positions using K1 (Red) and K3 (Green) rules, with atomic reuse for K3 Green SPLIT operations.

## When to Use
Triggered for tasks involving:
- K1 (Red) when both red cards are in positions 1–3
- K3 (Green) when green cards are split (one in 1–3, one in 4–6) or clustered (both in 1–3)

## Inputs / Expected Context
- Queue with six distinct cards (R, B, G colors, each appearing twice)
- Inspection colors mapped to K1 (Red), K2 (Blue), K3 (Green)

## Workflow
1. **K1 (Red) - BOTH_LEFT**: When both red cards are in positions 1–3, press K1 to swap the second red card (position 3) with the blue card in position 4.  
   - *Evidence*: Trajectory H12, Step 1:  
     - **Before**: `["G99","R27","R61","B81","G39","B87"]`  
     - **After**: `["G99","R27","B87","B81","G39","R61"]`  

2. **K3 (Green) - SPLIT**:  
   [reuse skill: k3-green-split-rearrangement | when: green cards are split | provides: move left green to position 4 and right green to position 6]  
   - *Evidence*: Trajectory H12, Step 2:  
     - **Before**: `["G99","R27","B87","B81","G39","R61"]`  
     - **After**: `["G99","R27","B81","G39","R61","B87"]`  

3. **K3 (Green) - BOTH_LEFT**: When both green cards are in positions 1–3, press K3 to move the second green card (position 3) to position 4 and shift others left.  
   - *Evidence*: Trajectory H12, Step 4:  
     - **Before**: `["G99","R27","G39","R61","B87","B81"]`  
     - **After**: `["B87","G99","R27","G39","R61","B81"]`  

## Verification
Confirm:
- For K1 (Red) - BOTH_LEFT: Red card originally in position 3 is now in position 4, and blue card originally in position 4 is in position 3.
- For K3 (Green) - SPLIT: Left green card is in position 4, right green card is in position 6 (via reuse of `k3-green-split-rearrangement`).
- For K3 (Green) - BOTH_LEFT: Second green card (originally in position 3) is now in position 4, others shifted left.

## Constraints / Guardrails
- Only applicable for the specific rules documented in this skill.
- K3 (Green) - SPLIT requires exactly two green cards split across queue halves.
- K3 (Green) - BOTH_LEFT requires both green cards in positions 1–3.

## Output
Queue state with resolved positions for red and green cards based on key presses and atomic reuse.
