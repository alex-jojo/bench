---
name: state-prediction-q07-h13
description: |
  Skill: Color-Specific Rearrangement Based on Positional Cases using shared case detection
---

### Skill: Color-Specific Rearrangement Based on Positional Cases

**Rules:**
- **For a key's color (e.g., K3 for green):**
  - **If both cards are in the right half (positions 4–6):** Move the **leftmost card** one position to the **left**.
  - **If split (one card in left half, one in right):** Move the **left card** one position to the **right**.

**Applicability:**
- This rule applies to the keys **K1 (blue)**, **K2 (red)**, and **K3 (green)** as per the `inspection_colors` mapping.
- Validated by **trajectory H13** (ID: H13), where pressing K3 (green) and K2 (red) followed these rules to achieve the goal.

**Unresolved Cases:**
- **Both cards in the left half (positions 1–3):** The effect is untested and could vary (e.g., moving cards to the right or swapping). Further evidence is needed to determine the exact behavior.

**Evidence:**
- **Step 1 (K3, green):** Both greens in positions 4 and 6 (BOTH_RIGHT) → moved leftmost green (pos 4) to pos 5.
- **Step 2 (K3, green):** Both greens in positions 5 and 6 (BOTH_RIGHT) → moved leftmost green (pos 5) to pos 4.
- **Step 3 (K2, red):** Split (pos 2 and 6) → moved left red (pos 2) to pos 3.
- **Step 4 (K2, red):** Split (pos 3 and 6) → moved left red (pos 3) to pos 4.

**Outcome:**  
The trajectory achieved the goal within the budget (reward 1), confirming the rules' validity for the observed cases.

## Purpose
Apply color-specific positional transformations based on card distribution cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) using a shared classification system.

## When to Use
- When executing color-based rearrangement actions for keys K1 (blue), K2 (red), or K3 (green) in the queue.
- After determining card position cases via the shared classification skill.

## Inputs / Expected Context
- Current queue state (six distinct card IDs).
- Target color (B, R, or G) corresponding to the key (K1, K2, K3).
- Inspection_colors mapping: {"K1": "B", "K2": "R", "K3": "G"}.
- Pre-classified card position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) from the shared skill.

## Workflow
1. [reuse skill: color-position-case-handling | when: determining card position cases | provides: BOTH_LEFT/BOTH_RIGHT/SPLIT classification]
2. **Apply Transformation**:
   - **BOTH_RIGHT**: Move leftmost card one position left.
   - **SPLIT**: Move left card one position right.
   - **BOTH_LEFT**: [Unresolved, requires additional evidence]

## Verification
- Confirm the case classification matches the observed card positions.
- Validate that transformations follow the specified rules for the identified case.

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.

## Output
- Modified queue state after applying color-specific positional transformations.
