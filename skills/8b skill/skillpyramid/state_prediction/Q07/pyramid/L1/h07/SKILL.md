---
name: state-prediction-q07-h07
description: |
  Skill: Observed Rearrangement Rules for Keys K1 and K2 with card-halves-rearrangement reuse
---

# Skill: Observed Rearrangement Rules for Keys K1 and K2  

## Purpose
Apply specific rearrangement rules for keys K1 (Blue) and K2 (Red) based on card position splits, using a shared card movement operation for split cases.

## When to Use
- When pressing K1 (Blue) or K2 (Red) in a state where their associated color cards are split (one in each half).
- When handling both-right cases for K2 (Red) as defined in the trajectory.

## Inputs / Expected Context
- The current queue state with six distinct cards.
- The color associated with the pressed key (K1: Blue, K2: Red).
- The split case (one card in left half, one in right half) or both-right configuration for K2.

## Workflow
1. **For K1 (Blue) split case:**  
   [reuse skill: card-halves-rearrangement | when: split case | provides: card movement between halves]  

2. **For K2 (Red) split case:**  
   [reuse skill: card-halves-rearrangement | when: split case | provides: card movement between halves]  

3. **For K2 (Red) both-right case:**  
   - Move the left card (from positions 4–6) to position 3 (left half).  
   - Example: Initial positions `4 (R50)` and `6 (R62)` → After pressing K2, `R50` moves to position `3`.

## Verification
- Confirm the moved cards occupy positions 3 and 4 (or 2 and 5) in the new queue.  
- Validate K2's both-right case logic with the provided trajectory examples.

## Constraints / Guardrails
- Only applicable to split cases for K1/K2 and K2's both-right case.  
- Relies on `card-halves-rearrangement` for split-case movement logic.  
- Does not handle unobserved cases (e.g., K3 rules, both-left configurations).

## Output
- A new queue state with the target color's cards rearranged according to K1/K2 rules, using shared card movement logic for split cases.
