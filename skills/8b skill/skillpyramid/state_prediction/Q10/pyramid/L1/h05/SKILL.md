---
name: state-prediction-q10-h05
description: |
  Skill that delegates position-case detection and rearrangement to the shared skill, focusing on task-specific rule application for K1 (G), K2 (B), and K3 (R)
---

# Skill: Task-Specific Rearrangement with Shared Position Detection

## Purpose
Applies key-specific transformation rules after detecting card position cases using the shared position-case-detection-and-rearrangement skill.

## When to Use
- When executing actions for K1 (G), K2 (B), or K3 (R) based on detected position cases
- After confirming the position-case classification via the shared skill

## Inputs / Expected Context
- Current queue state with six distinct card IDs
- Target key (K1, K2, or K3) and its associated color (G, B, or R)
- Predefined case-specific rules for the key

## Workflow
1. **Detect Position Case**: Use [reuse skill: position-case-detection-and-rearrangement | when: detecting position cases and applying key-specific rules | provides: consistent case detection and transformation logic]
2. **Apply Key-Specific Rules**:
   - **K1 (G)**:
     - *BOTH_RIGHT*: Shift left G card left by one position
     - *SPLIT*: Move front G card to front position
   - **K2 (B)**:
     - *SPLIT*: Shift back B card left by one position
   - **K3 (R)**:
     - *BOTH_LEFT or SPLIT*: Swap R cards
   - **No Change Cases**: Maintain queue if both cards are in BOTH_LEFT or BOTH_RIGHT (as defined in shared skill)

## Verification
- Confirm queue transformations match expected outcomes for the key's rules
- Ensure consistency with shared skill's case detection logic

## Constraints / Guardrails
- Relies on the shared skill for case detection
- Unresolved cases (e.g., K2 BOTH_RIGHT) require further validation
- Rules are consistent within an instance but may vary between instances

## Output
- Updated queue after applying key-specific transformations based on detected position cases
