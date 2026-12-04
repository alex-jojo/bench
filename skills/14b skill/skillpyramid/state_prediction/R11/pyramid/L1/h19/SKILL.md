---
name: state-prediction-r11-h19
description: |
  Button K2 toggles CD track presence via shared mechanism with state-specific exceptions
---

# Button K2 Track Toggle with State-Specific Behavior

## Purpose
Toggle the CD track via the shared track-toggle-inspection-pair mechanism, with additional state-specific rules for edge cases

## When to Use
When pressing K2 to toggle CD track presence, particularly in scenarios with conflicting map states or indirect connections

## Inputs / Expected Context
- Current track map state
- Inspection pair CD assigned to K2
- Potential presence of connected tracks (AD, DE) that may interact with CD

## Workflow
1. [reuse skill: track-toggle-inspection-pair | when: K2 pressed | provides: toggle CD track presence/absence]
2. If CD is present, remove it (per standard toggle logic)
3. If CD is absent, add it (per standard toggle logic)
4. For conflicting states (e.g., CD remains present after toggle), apply state-specific rules:
   - If AD or DE tracks exist, prioritize their preservation over CD toggle
   - If map contains more than 3 tracks, defer to indirect connection validation

## Verification
Confirm CD track state has been toggled, and verify no unintended removal of AD/DE tracks if present

## Constraints / Guardrails
- May produce inconsistent results when AD/DE tracks exist due to state-specific overrides
- Does not guarantee CD toggle consistency across all map configurations
- Preserves original step 3 behavior where K2 affects non-CD tracks

## Output
CD track toggled between present/absent states, with potential preservation of connected tracks (AD/DE) based on map configuration
