---
name: state-prediction-q05-h07
description: |
  Executes Blue card rearrangement actions for K1 based on positional states, delegating to a standardized shared skill.
---

# State Prediction Q05-H07

## Purpose
Executes Blue card rearrangement actions for K1 based on positional states, delegating to a standardized shared skill.

## When to Use
- When K1 (Blue) is pressed
- When Blue cards are in BOTH_RIGHT, SPLIT, or BOTH_LEFT states

## Inputs / Expected Context
- A queue of six distinct cards with IDs
- K1 key press
- Positional state of Blue cards (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. **Detect K1 press** for Blue cards
2. **Identify positional state** of Blue cards (BOTH_LEFT, BOTH_RIGHT, SPLIT)
3. [reuse skill: color-position-rearrangement | when: identified state | provides: standardized color rearrangement]
4. **Cost one action** regardless of queue change

## Verification
- Confirm Blue cards' positional state before and after action
- Ensure action cost is applied
- Validate rearrangement follows shared skill's rules

## Constraints / Guardrails
- Only handles K1 (Blue) actions
- Relies on color-position-rearrangement for implementation details
- Action cost is always applied

## Output
A rearranged queue with Blue cards moved according to standardized rules for their positional state
