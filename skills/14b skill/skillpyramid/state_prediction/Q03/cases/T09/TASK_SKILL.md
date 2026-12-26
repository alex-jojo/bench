# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) based on the inspected color, branch classification (BOTH_LEFT/SPLIT/BOTH_RIGHT), and key-specific permutation rules.

## Possible Strategies
1. **Determine the inspected color** based on the key pressed (K1: G, K2: R, K3: B).
2. **Classify the branch** (BOTH_LEFT, SPLIT, BOTH_RIGHT) by locating the two cards of the inspected color in the queue.
3. **Apply the key-specific permutation rule** for the determined branch, using observed patterns from past trajectories.

## Retrieved Lessons
- **inspect-color-determine-branch-for-permutation**: Used to classify the branch (BOTH_LEFT/SPLIT/BOTH_RIGHT) for the inspected color.
- **state-prediction-q03-h07**: Confirmed that for K1 (G) with **BOTH_RIGHT** branch, positions **2 and 6** are swapped.
- **state-prediction-q03-h14**: Provides additional context on key-specific rules, though some branches remain untested.

## Execution Checklist
1. **Identify the inspected color** based on the key pressed (K1: G, K2: R, K3: B).
2. **Locate the positions** of the two cards of the inspected color in the current queue.
3. **Classify the branch**:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **SPLIT**: One card in 1–3, one in 4–6.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
4. **Apply the permutation rule** for the key and branch:
   - For **K1 (G)** with **BOTH_RIGHT**: Swap positions **2 and 6**.
5. **Generate the new queue state** by applying the swap.

## Cautions
- Permutation rules are derived from limited observations and may not cover all edge cases.
- Only the **BOTH_RIGHT** case for K1 is confirmed; other branches (BOTH_LEFT, SPLIT) for K1 are untested.
- Ensure the branch classification is accurate before applying any permutation rule.

Current observations and environment feedback always override this skill.