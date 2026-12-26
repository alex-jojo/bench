---
name: state-prediction-r02-h03
description: |
  Skill: Button Actions Based on Inspection Pair Relationships (Delegates to Track Edit Logic)
---

## Skill: Button Actions Based on Inspection Pair Relationships

**Rules Observed:**
- **K1 (AB):**
  - *Disconnected*: Remove AC (Trajectory H03, Step 3).
  - *Indirect*: Add AB (Trajectory H03, Step 5).
  - *Direct*: Add CD (Trajectory H03, Step 6).
- **K2 (CD):**
  - *Direct*: Remove CD (Trajectory H03, Step 1).
  - *Indirect*: Remove AD (Trajectory H03, Step 2).
  - *Disconnected*: Add BC (Trajectory H03, Step 4).
- **K3 (BE):**
  - *Indirect*: Add DE (Trajectory H03, Step 7).

**Unresolved Cases:**
- No other instances of K1/CD in different relationships.
- K3's rules only tested once.
- Potential variations in edit targets for same button/relationship not observed.

**Applicability:**
- These rules apply to the given trajectory H03.
- Further testing needed to confirm consistency across different states.

## Workflow
[reuse skill: track-edit-based-on-relationship | when: button press requires track modification | provides: relationship evaluation and track edit application]
1. Identify the button pressed (K1, K2, or K3) and its assigned inspection pair (AB, CD, or BE).
2. Use the `track-edit-based-on-relationship` skill to:
   - Evaluate the pre-press relationship between the inspection pair's stations.
   - Apply the predefined track edit based on the button and relationship.
3. Confirm the track map has been modified according to the rule for the button/relationship combination.

## Constraints / Guardrails
- Edit targets depend on the button and relationship (defined in higher-level skills).
- Relationship evaluation must be done before the button press.
- Does not handle edge cases where multiple valid edits exist for a relationship.
- Specific button/relationship/edit mappings remain as observed in original rules.
