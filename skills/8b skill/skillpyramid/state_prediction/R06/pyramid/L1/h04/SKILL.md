---
name: state-prediction-r06-h04
description: |
  Analyzes the inspection pair CD for button K2, determining pre-press relationships and button press effects using standardized connectivity checks
---

# State Prediction for K2 (CD)

## Purpose
Analyzes the inspection pair CD for button K2, determining pre-press relationships and the button's effect on track presence and connectivity using standardized connectivity checks.

## When to Use
- When evaluating the pre-press relationship of inspection pair CD
- When analyzing trajectory data for contradictions in button press effects

## Inputs / Expected Context
- Current track configuration (including AC, AD, and CD)
- Inspection pair CD
- Trajectory data showing post-press state of CD

## Workflow
1. [reuse skill: track-presence-connectivity-check | when: checking pre-press relationship | provides: direct/indirect/disconnected classification]
   - Inputs: Current tracks (AC, AD) and inspection pair CD
   - Output: "disconnected" (no direct track CD, but AC/AD create an indirect path)
2. **Button Press Analysis**:
   - K2 toggles CD's presence (add if absent, remove if present)
   - Initial state: CD is absent → press should add it
   - Observed trajectory: CD is removed after press → contradiction
3. **Provisional Rule**:
   - K2 removes CD regardless of its presence (conflicts with toggle logic)
   - Valid when CD exists (e.g., in later trajectory steps)
   - Unresolved conflict with initial state logic

## Verification
- Confirm track-presence-connectivity-check outputs "disconnected" for CD in initial state
- Validate that trajectory data matches expected toggle behavior or provisional rule

## Constraints / Guardrails
- Relies on track-presence-connectivity-check for accurate relationship classification
- Assumes AC and AD tracks are present in initial state
- Does not resolve contradictions between toggle logic and observed effects

## Output
- Pre-press relationship: disconnected (via AC/AD indirect path)
- Button press effect: provisional rule suggests CD removal regardless of presence
