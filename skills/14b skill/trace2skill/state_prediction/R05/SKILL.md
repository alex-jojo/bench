# Complete skill directory

## File SKILL.md

---
name: r05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state using the Rule Table below. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Rule Application Workflow
1. **Identify the inspection pair** from `inspection_pairs` using the action button
2. **Determine the pre-press relationship** (direct/indirect/disconnected) between the pair's stations
3. **Apply the rule**: 
   - *Disconnected*: Add the inspection pair's track
   - *Direct*: Remove the inspection pair's track
   - *Indirect*: No change
4. **Only edit the inspection pair's track**; ignore all other tracks

### Critical Constraints
- The inspection pair *always* identifies the exact track to edit (e.g., K3=BE → only BE is edited)
- Do not modify unrelated tracks (e.g., adding CE when K3=BE is pressed)
- Relationship classification must be done *before* applying any edits
- **Strict Track Targeting**: Each button press must modify only the track specified in `inspection_pairs` for that action. For example, K2 always affects CD, regardless of other connectivity factors.
- **Track Validation**: Before applying an edit, verify the exact track pair from `inspection_pairs`. Treat tracks like BE and CE as distinct, even if they share letters. Use precise string matching to avoid alphabetical confusion.


### Button-specific Transition Logic

Always verify the inspection pair's relationship before applying edits:
- **K1 (AB)**:
  - If AB is *indirect* (e.g., via C), remove AC (H10 Step 3)
  - If AB is *disconnected*, add AB (H19 Step 5)
  - If AB is *direct*, add DE (H19 Step 6)
- **K2 (CD)**:
  - If CD is *disconnected*, remove AE (H08)
  - If CD is *indirect* (via A/E), add BC (H10/H19)
- **K3 (BE)**:
  - If BE is *disconnected*, add CE (H10 Step 1)
  - If BE is *indirect*, add BE (H19)
  - If BE is *direct*, remove BD (H19 Step 3)

Note: Target tracks may differ from the inspection pair (e.g., K2 affects AE despite CD being the inspection pair).


### Verification Checklist
1. Identify the inspection pair from the button (K1=AB, K2=CD, K3=BE)
2. Check their pre-press relationship (direct/indirect/disconnected)
3. Apply rules[action][relationship] **only** to the inspection pair's track
4. Ensure all other tracks remain unchanged


### Reference
For detailed rule tables and examples, see [references/transition-rule-evidence.md](references/transition-rule-evidence.md)


## Rule Table

| Action | Inspection Pair | Pre-Press Relationship | Operation | Target Track |
|--------|-----------------|------------------------|-----------|--------------|
| K1     | AB              | indirect               | remove    | AC           |
| K1     | AB              | disconnected           | add       | AB           |
| K1     | AB              | direct                 | add       | DE           |
| K2     | CD              | disconnected           | remove    | AE           |
| K2     | CD              | indirect               | add       | BC           |
| K3     | BE              | disconnected           | add       | CE           |
| K3     | BE              | indirect               | add       | BE           |
| K3     | BE              | direct                 | remove    | BD           |


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Detailed examples of relationship classification and edit operations
---

# Track Edit Rules by Relationship Type

## Relationship Classification Rules
| Relationship Type | Definition | Example |
|------------------|------------|---------|
| **Direct** | Track exists between stations | AB is present → relationship is direct |
| **Indirect** | No direct track, but connected via other stations | A-B-C exists but no AB track |
| **Disconnected** | No route exists between stations | No tracks connect A and B |

## Edit Operations by Relationship
| Relationship | Action | Target Track | Example |
|-------------|--------|--------------|---------|
| Disconnected | Add | Inspection pair track | K3 (BE) pressed → add BE |
| Direct | Remove | Inspection pair track | K1 (AB) pressed → remove AB |
| Indirect | No change | N/A | No edit performed |

## Failure Patterns
- **Incorrect track selection**: Editing tracks other than the inspection pair (e.g., adding CE when K3=BE is pressed)
- **Action misapplication**: Removing instead of adding for disconnected relationships, or vice versa
- **Ignoring relationship state**: Applying edits without checking the pre-press relationship

