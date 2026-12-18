---
name: state-prediction-r10-h18
description: |
  Skill with integrated track presence check for relationship classification
---

## Purpose
Determines the pre-press relationship (direct/indirect/disconnected) for inspection pairs using track presence checks and applies button-specific edit rules.

## When to Use
When evaluating the initial state of inspection pairs (AB, CD, BE) before any button press.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (e.g., AB, CD, BE)

## Workflow
1. [reuse skill: track-presence-check | when: checking AB track presence | provides: direct/disconnected]  
   - If "direct" → apply K1 rule for direct AB  
   - If "disconnected" → apply K1 rule for disconnected AB  
2. [reuse skill: track-presence-check | when: checking CD track presence | provides: direct/disconnected]  
   - If "direct" → apply K2 rule for direct CD  
   - If "disconnected" → apply K2 rule for disconnected CD  
3. [reuse skill: track-presence-check | when: checking BE track presence | provides: direct/disconnected]  
   - If "direct" → apply K3 rule for direct BE  
   - If "disconnected" → apply K3 rule for disconnected BE  

## Supported Rules
- **K1 (AB):**  
  - Disconnected → Adds track AB  
  - Direct → Adds track BD (untested scenario)  
- **K2 (CD):**  
  - Direct → Removes track CD  
  - Disconnected → Adds track CD  
- **K3 (BE):**  
  - Disconnected → Adds track BE  
  - Direct → Adds track BE (no alternative observed)  

## Verification
- Confirm track-presence-check returns "disconnected" for AB, CD, BE in initial state.  
- Validate button edits align with pre-press relationship classifications.  

## Constraints / Guardrails
- Relies on track-presence-check for initial state evaluation.  
- Assumes button effects follow documented patterns (e.g., K1 adds AB for disconnected, K2 removes CD for direct).  
- Does not handle indirect relationships or dynamic changes beyond initial state.  

## Output
- Pre-press relationship classification (disconnected for AB, CD, BE)  
- Button-specific edit action based on classification
