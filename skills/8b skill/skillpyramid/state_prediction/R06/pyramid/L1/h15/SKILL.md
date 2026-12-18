---
name: state-prediction-r06-h15
description: |
  Skill Output with Reuse Integration
---

# Track Map Button Interaction Skill

## Purpose
Determines the pre-press relationship classification for button presses using track presence and connectivity checks.

## When to Use
- Before pressing a button to classify the pre-press relationship of an inspection pair
- When validating toggle rules for track modifications

## Inputs / Expected Context
- Current track configuration
- Inspection pair assigned to the button (e.g., "AB", "CD", "BE")
- Button action (toggle operation)

## Workflow
1. **Classify Pre-Press Relationship**  
   - [reuse skill: track-presence-connectivity-check | when: evaluating inspection pair pre-press | provides: direct/indirect/disconnected classification]  
   - Use classification to determine initial state before toggle

2. **Validate Toggle Rule**  
   - Compare pre-press classification with post-press state  
   - Confirm track addition/removal matches expected behavior  
   - Flag inconsistencies (e.g., failed toggle operations)

3. **Document Observations**  
   - Record direct/indirect/disconnected classifications  
   - Note data inconsistencies or unobserved modifications

## Verification
- Confirm classifications match actual track states and connectivity  
- Validate toggle rules against observed trajectory data  
- Ensure reuse reference correctly identifies inspection pairs

## Constraints / Guardrails
- Relies on track-presence-connectivity-check for classification  
- Assumes undirected tracks (AB = BA)  
- Does not handle multi-button interactions or state persistence

## Output
- Pre-press relationship classification (direct/indirect/disconnected)  
- Toggle rule validation status  
- Documentation of observed inconsistencies
