---
name: state-prediction-q09-h13
description: |
  Provisional Skill for Instance Q09 with shared card-swapping operation
---

# Provisional Skill for Instance Q09

## Purpose
Apply color-specific queue reorganization rules using a reusable card-swapping mechanism based on inspection color distribution.

## When to Use
Triggered when the inspection key (K1/K2/K3) is pressed and its assigned color's two cards are in:
- BOTH_LEFT (both in positions 1–3)
- BOTH_RIGHT (both in positions 4–6)
- SPLIT (one in left half, one in right half)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (R/B/G) mapped to the pressed key
- Precise positions of the two cards matching the inspection color

## Workflow
1. Identify the two cards of the inspection color in the queue
2. Determine their spatial configuration:
   - BOTH_LEFT if both in positions 1–3
   - BOTH_RIGHT if both in positions 4–6
   - SPLIT if one in left half and one in right half
3. [reuse skill: swap-cards-across-halves-based-on-color-position | when: configuration detected | provides: card repositioning based on higher-level rules]

## Verification
Confirm that card positions have been modified according to the higher-level skill's rules for the detected configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT) and that the inspection color's card distribution matches the trigger condition.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist
- Does not define specific swap patterns - those are handled by higher-level skills
- Assumes queue maintains six distinct cards throughout the operation
- Avoid assumptions for untested cases (see unresolved cases below)

## Output
Modified queue state with cards repositioned according to the inspection color's configuration and the referenced skill's rules

### Key Actions and Observed Effects:

- **K1 (Red Inspection):**  
  When both red cards are in the **right half** (positions 4–6), pressing K1 triggers [reuse skill: swap-cards-across-halves-based-on-color-position | when: BOTH_RIGHT | provides: full-half swap with rotation].  
  - *Example (Trajectory H13, Step 1):*  
    Initial: `["G23","B47","B8","R48","R68","G89"]`  
    After K1: `["B47","B8","R48","R68","G89","G23"]`  
    *Observation:* The first three cards (`G23`, `B47`, `B8`) move to the end, and the last three (`R48`, `R68`, `G89`) shift left, with `G23` ending in position 6.  

- **K2 (Blue Inspection):**  
  - **BOTH_LEFT (blues in positions 1–2):**  
    Pressing K2 triggers [reuse skill: swap-cards-across-halves-based-on-color-position | when: BOTH_LEFT | provides: positions 2↔3 and 3↔4 swap].  
    - *Example (Trajectory H13, Step 2):*  
      Initial: `["B47","B8","R48","R68","G89","G23"]`  
      After K2: `["B47","R48","R68","G89","G23","B8"]`  
      *Observation:* `B8` (pos 2) → `R48` (pos 3), `R48` (pos 3) → `R68` (pos 4), `R68` (pos 4) → `G89` (pos 5).  

  - **SPLIT (blues in positions 1 and 6):**  
    Pressing K2 triggers [reuse skill: swap-cards-across-halves-based-on-color-position | when: SPLIT | provides: position 1↔5 swap].  
    - *Example (Trajectory H13, Step 4):*  
      Initial: `["B47","G89","R68","R48","G23","B8"]`  
      After K2: `["G23","G89","R68","R48","B47","B8"]`  
      *Observation:* `B47` (pos 1) ↔ `G23` (pos 5).  

  - **BOTH_RIGHT (blues in positions 5–6):**  
    Pressing K2 triggers [reuse skill: swap-cards-across-halves-based-on-color-position | when: BOTH_RIGHT | provides: first three cards left rotation].  
    - *Example (Trajectory H13, Step 5):*  
      Initial: `["G23","G89","R68","R48","B47","B8"]`  
      After K2: `["R68","G23","G89","R48","B47","B8"]`  
      *Observation:* `G23` (pos 1) → pos 2, `G89` (pos 2) → pos 3, `R68` (pos 3) → pos 1.  

- **K3 (Green Inspection):**  
  When both green cards are in the **right half** (positions 4–5), pressing K3 triggers [reuse skill: swap-cards-across-halves-based-on-color-position | when: BOTH_RIGHT | provides: position 2↔4 swap].  
  - *Example (Trajectory H13, Step 3):*  
    Initial: `["B47","R48","R68","G89","G23","B8"]`  
    After K3: `["B47","G89","R68","R48","G23","B8"]`  
    *Observation:* `R48` (pos 2) ↔ `G89` (pos 4).  

### Unresolved Cases:  
- K1's behavior when red cards are **split** or in the **left half** is untested.  
- K3's behavior when greens are **split** or in the **left half** is untested.  
- K2's behavior when blues are **split** (other than position 1 and 6) is untested.  

### Applicability:  
Use the above rules when the inspection color's cards are in the specified halves (BOTH_LEFT, SPLIT, BOTH_RIGHT). For untested cases, avoid assumptions and treat as unknown.  

### Trajectory Evidence:  
- Trajectory H13 confirms K1 (BOTH_RIGHT), K2 (BOTH_LEFT, SPLIT, BOTH_RIGHT), and K3 (BOTH_RIGHT) effects.
