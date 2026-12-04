---
name: state-prediction-q08-h20
description: |
  Provisional Skill for Instance Q08 with reused inspection logic
---

# Provisional Skill for Instance Q08

## Purpose
Apply instance-specific card movement rules based on key presses and card positions, delegating configuration detection to a shared atomic capability.

## When to Use
Use when executing key presses (K1, K2, K3) in trajectory H20, requiring position-based card movements.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Key pressed (K1, K2, or K3) with its assigned color (G, R, or B)
- Predefined rule set for the key and configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. [reuse skill: color-position-inspection-and-action | when: determining card configuration | provides: configuration type (BOTH_LEFT, BOTH_RIGHT, SPLIT)]
2. Apply the following instance-specific rules based on the configuration:
   - **K1 (G):**  
     - *BOTH_LEFT:* Move the right G card to the end (position 6).  
       *Evidence:* Step 6 (before: G11 at 1, G25 at 3 → after: G25 moves to 6).  
     - *SPLIT:* Move the right G card to the front (position 1).  
       *Evidence:* Step 5 (before: G25 at 3, G11 at 4 → after: G11 moves to 1).  
   - **K3 (B):**  
     - *SPLIT:* Move the right B card to the front (position 1), and the left B card to position 4.  
       *Evidence:* Step 1 (before: B16 at 3, B89 at 6 → after: B89 at 1, B16 at 4).  
   - **K2 (R):**  
     - *SPLIT:* Move the left R card to the end (position 6).  
       *Evidence:* Step 3 (before: R51 at 2, R99 at 4 → after: R51 moves to 6).  

## Verification
- Confirm that the configuration was determined via the shared inspection skill.
- Verify that the correct instance-specific rule was applied for the key and configuration.
- Ensure all observed cases in trajectory H20 are handled as per evidence.

## Constraints / Guardrails
- Specific rules for each key and configuration are instance-specific and must be defined externally.
- The same key and configuration always apply the same rule (no variability within a single instance).
- Unresolved cases (e.g., untested configurations) should be explicitly noted and avoided unless validated.
- The shared inspection skill must be called before applying any rule.

## Output
- A determined action (swap/move rule) based on the key and configuration of the assigned color cards, as defined in the instance-specific rules.
