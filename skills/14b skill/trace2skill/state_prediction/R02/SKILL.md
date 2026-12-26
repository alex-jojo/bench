# Complete skill directory

## File SKILL.md

---
name: r02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Inspection Pair Workflow
1. **Identify the inspection pair** from `action` using `inspection_pairs` (e.g., K1 → AB).
2. **Classify the pre-press relationship** between the pair's stations:
   - *Direct*: Track exists between the pair
   - *Indirect*: No direct track but connected via other stations
   - *Disconnected*: No route exists
3. **Consult the rule table** for `rules[action][relationship]` to determine the operation (add/remove) and exact target track.
4. **Apply the edit**:
   - Target *only* the inspection pair's track (e.g., CD for K2).
   - Apply exactly one edit (add/remove) per action.
5. **Validate** by comparing the before/after states against the rule's expected outcome.

### Button-Specific Rules
- **K1 (AB)**:
  - *Direct*: Remove AB
  - *Indirect*: Add AB
  - *Disconnected*: Add AB
- **K2 (CD)**:
  - *Direct*: Remove CD
  - *Indirect*: Add CD
  - *Disconnected*: Add CD
- **K3 (BE)**:
  - *Direct*: Remove BE
  - *Indirect*: Add DE
  - *Disconnected*: Add BE

### Consistency Enforcement
- Each button-relationship pair has a fixed edit rule (e.g., K3 with indirect BE → add DE every time).
- **Critical**: Ignore all other tracks on the map when applying the action.

### Edge Cases
- If multiple paths exist, only modify the inspection pair's track.
- Use explicit state checks for conflicting classifications (e.g., K1 adds CD when AB is direct).

### Reference
See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for rule table examples and edge cases.


## File references/transition-rule-evidence.md

# Transition Rule Evidence

## Rule Table Examples
| Button | Inspection Pair | Pre-Relationship | Edit Action |
|--------|------------------|------------------|-------------|
| K1     | AB               | Direct           | Remove AB   |
| K1     | AB               | Indirect         | Add AB      |
| K1     | AB               | Disconnected     | Add AB      |
| K2     | CD               | Direct           | Remove CD   |
| K2     | CD               | Indirect         | Add CD      |
| K2     | CD               | Disconnected     | Add CD      |
| K3     | BE               | Direct           | Remove BE   |
| K3     | BE               | Indirect         | Add DE      |
| K3     | BE               | Disconnected     | Add BE      |

## Success Record Examples
- **K1 (disconnected)**: Add AB (H02/H10)
- **K1 (direct)**: Remove AB, add CD (H11)
- **K2 (disconnected)**: Add CD (H02/H10/H13)
- **K3 (indirect)**: Add DE (H10/H11)
- **K3 (disconnected)**: Add BE (H13)

## Conflict Resolution
- When multiple paths exist, only modify the inspection pair's track (e.g., K1 adds CD when AB is direct).

