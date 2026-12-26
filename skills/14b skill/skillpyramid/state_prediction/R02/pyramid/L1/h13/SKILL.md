---
name: state-prediction-r02-h13
description: |
  Button Press Effects Based on Inspection Pair Relationships (Delegates to Track Edit Logic)
---

### Button Press Effects Based on Inspection Pair Relationships

**Observed Rules from Trajectory H13:**

1. **K3 (BE) Button:**
   - **Disconnection (B-E disconnected):** Pressing K3 **adds BE** (Step 5).  
     *Observation:* When B and E are disconnected, the button adds the direct track BE.
   - **Indirect Connection (B-E connected via C):** Pressing K3 **adds DE** (Step 2).  
     *Observation:* When B-E are indirectly connected, the button adds a track (DE) that connects E to another station (D), possibly aiding the goal.

2. **K2 (CD) Button:**
   - **Disconnection (C-D disconnected):** Pressing K2 **adds BC** (Step 1).  
     *Observation:* When C-D are disconnected, the button adds a track (BC) connecting C to a new station (B).
   - **Indirect Connection (C-D connected via E):** Pressing K2 **removes AD** (Step 3).  
     *Observation:* When C-D are indirectly connected, the button removes a track (AD) unrelated to the inspection pair.

3. **K1 (AB) Button:**
   - **Disconnection (A-B disconnected):** Pressing K1 **removes CE** (Step 4).  
     *Observation:* When A-B are disconnected, the button removes a track (CE) unrelated to the inspection pair.

**Applicability and Unresolved Cases:**
- These rules apply **only to the observed states** in trajectory H13. For example, K3’s effect on indirect B-E connections (adding DE) and K2’s removal of AD when C-D are indirectly connected are specific to this context.
- **Untested possibilities** include whether K2 would add CD when C-D are disconnected (contrary to Step 1) or if K1’s removal of CE is a general rule for disconnection.
- No evidence rules out alternative explanations, as the single trajectory does not confirm universal behavior.

**Cited Trajectory:**  
- **H13:**  
  - Step 1 (K2, CD disconnected → add BC)  
  - Step 2 (K3, BE indirect → add DE)  
  - Step 3 (K2, CD indirect → remove AD)  
  - Step 4 (K1, AB disconnected → remove CE)  
  - Step 5 (K3, BE disconnected → add BE)

## Purpose
Apply button-specific track edits based on the pre-press relationship between the inspection pair's stations, delegating the relationship evaluation and edit application to a shared lower-level skill.

## When to Use
When executing button presses (K1, K2, K3) that require modifying tracks based on the connectivity state of their assigned inspection pairs (AB, CD, BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)
- Predefined rules mapping button/relationship to track edits (e.g., K3 adds BE when disconnected)

## Workflow
1. [reuse skill: track-edit-based-on-relationship | when: button press requires track modification based on inspection pair relationship | provides: relationship evaluation and track edit application]
   - Pass the predefined rules for this skill (e.g., K3 adds BE when disconnected, K2 removes AD when CD is indirectly connected) to the shared skill.

## Verification
- Confirm the shared skill was called with the correct predefined rules for this skill.
- Verify the track edit matches the button-specific rule for the observed relationship as defined in this skill.
- Ensure the edit was applied to the correct track as defined by this skill's rules.

## Constraints / Guardrails
- Button-specific rules (e.g., K3 adds BE when disconnected) are defined in this skill and must be passed to the shared skill.
- Relationship evaluation and general edit application are delegated to the shared skill.
- Does not handle edge cases where multiple valid edits exist for a relationship.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules defined in this skill.
