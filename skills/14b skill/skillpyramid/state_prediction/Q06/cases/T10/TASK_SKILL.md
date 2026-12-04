# Card Rearrangement Prediction for Q06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the inspected color's position case (BOTH_LEFT, SPLIT, BOTH_RIGHT) using observed transformation rules.

## Possible Strategies
1. Identify the inspected color based on the pressed key (K1=G, K2=B, K3=R)
2. Locate the two cards of the inspected color in the queue
3. Classify their positions into BOTH_LEFT, SPLIT, or BOTH_RIGHT
4. Apply the key-specific, case-dependent transformation rule from observed patterns

## Retrieved Lessons
- From *state-prediction-q06-h15*: K3 (Red) - SPLIT case swaps the left red card with position 4 and the right red card with position 6 (observed in step 3)
- From *color-distribution-based-rearrangement*: Transformations are position-specific and vary per key and distribution type
- From *hierarchical-card-rearrangement-framework*: Use observed rules for tested cases and avoid assumptions about untested configurations

## Execution Checklist
1. **Identify inspected color** (K3 → R)
2. **Locate R cards** in current queue: R33 (pos1), R55 (pos6)
3. **Classify position case** as SPLIT (one in left half, one in right half)
4. **Apply K3/SPLIT rule**: 
   - Swap left red (pos1) with position 4 (G66)
   - Swap right red (pos6) with position 5 (G91)
5. **Verify result** matches expected transformation pattern

## Cautions
- Do not assume rules for untested cases (e.g., K3's behavior for BOTH_LEFT if not explicitly observed)
- Ensure position case classification is strictly followed (positions 1-3 = left, 4-6 = right)
- Avoid applying rules from other instances (e.g., K3's SPLIT rule may vary between Q06 and other tasks)

Current observations and environment feedback always override this skill.