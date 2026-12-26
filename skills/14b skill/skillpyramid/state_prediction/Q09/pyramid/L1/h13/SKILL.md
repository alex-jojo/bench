---
name: state-prediction-q09-h13
description: |
  Skill for Instance Q09
---

# Skill for Instance Q09

## Purpose
Execute color-specific rearrangement rules for K1 (Red), K2 (Blue), and K3 (Green) inspections based on card positions in the queue.

## When to Use
Triggered during instance Q09 when inspecting colors via K1, K2, or K3 keys and applying branch-specific rearrangement rules.

## Inputs / Expected Context
- A queue of six distinct cards with positions 1–6
- Inspection color (K1: Red, K2: Blue, K3: Green)
- Branch determination (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on card positions

## Workflow
### K1 (Red inspection)
- **BOTH_RIGHT**: Move the first red card to the end, shifting others left.  
  *Evidence:* Trajectory H13, Step 1: `["G23","B47","B8","R48","R68","G89"]` → `["B47","B8","R48","R68","G89","G23"]`.

### K2 (Blue inspection)
- **BOTH_LEFT**: Move the second blue card (position 2) to the end.  
  *Evidence:* H13, Step 2: `["B47","B8","R48","R68","G89","G23"]` → `["B47","R48","R68","G89","G23","B8"]`.  
- **SPLIT**: Swap the left blue (position 1) with the fifth element.  
  *Evidence:* H13, Step 4: `["B47","G89","R68","R48","G23","B8"]` → `["G23","G89","R68","R48","B47","B8"]`.  
- **BOTH_RIGHT**: Swap positions 1 and 3.  
  *Evidence:* H13, Step 5: `["G23","G89","R68","R48","B47","B8"]` → `["R68","G23","G89","R48","B47","B8"]`.

### K3 (Green inspection)
[reuse skill: k3-green-split-rearrangement | when: K3 inspection with SPLIT branch | provides: Rearrange green cards to positions 4 and 6]

## Verification
- Confirm branch classification (BOTH_LEFT, BOTH_RIGHT, SPLIT) matches card positions for the inspected color.
- Validate queue state after applying rules for K1 and K2 using trajectory H13 as reference.
- Ensure K3 SPLIT cases are fully handled by `k3-green-split-rearrangement` without modifying other card positions.

## Constraints / Guardrails
- K1 rules are only validated for BOTH_RIGHT branch (other branches unresolved).
- K2 rules apply to BOTH_LEFT, SPLIT, and BOTH_RIGHT branches as observed.
- K3 logic is fully delegated to `k3-green-split-rearrangement` and only applicable for SPLIT configuration.

## Output
Queue state after applying branch-specific rearrangement rules for the inspected color.
