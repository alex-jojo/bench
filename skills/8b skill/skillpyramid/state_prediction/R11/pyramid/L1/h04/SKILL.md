---
name: state-prediction-r11-h04
description: |
  Applies button-specific track edits based on pre-press inspection pair relationships classified by track-relationship-classifier
---

## Purpose
Applies button-specific track edits based on pre-press inspection pair relationships classified by track-relationship-classifier.

## When to Use
- When predicting track map changes after a single button press.
- For trajectory H04, where button effects depend on inspection pair relationships.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. [reuse skill: track-relationship-classifier | when: pre-press inspection pair evaluation | provides: direct/indirect/disconnected classification]
2. Apply button-specific rules based on the classified relationship:  
   - **K1 (AB):**  
     - If **disconnected**, remove **CD**.  
     - If **indirect**, add **BE**.  
     - If **direct**, do nothing.  
   - **K2 (CD):**  
     - If **indirect**, add **DE**.  
     - If **disconnected**, add **CE**.  
   - **K3 (BE):**  
     - If **disconnected**, add **AE**.  
     - If **indirect**, add **AC**.  

## Verification
- Confirm edits match button-specific rules for classified relationships.
- Validate that only the targeted track is modified (addition/removal).

## Constraints / Guardrails
- Assumes undirected tracks (AB = BA).
- Does not account for future track changes (only pre-press state).
- Limited to observed conditions in H04; untested cases may behave differently.

## Output
- Modified track configuration after applying the button's effect.
