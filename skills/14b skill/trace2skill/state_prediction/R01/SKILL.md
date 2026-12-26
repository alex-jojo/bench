# Complete skill directory

## File SKILL.md

---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Reference
For detailed rule tables and success examples, see [references/transition-rules.md](references/transition-rules.md) and [references/transition-rule-evidence.md](references/transition-rule-evidence.md)

## Critical Validation Steps
1. Verify the inspection pair matches the button's assigned track (e.g., K2 = CD)
2. Confirm the pre-press relationship classification (direct/indirect/disconnected)
3. Apply the rule table's operation to the inspection pair's track only
4. Ensure the same button/relationship combination uses the same edit type across all instances

## Button-Specific Transition Rules

Apply these rules based on the inspection pair's pre-press relationship:
- **K1 (AB):**
  - *direct*: Remove AB
  - *indirect/disconnected*: Add AB
- **K2 (CD):**
  - *direct*: Remove CD
  - *indirect*: Add AD
  - *disconnected*: Add CD
- **K3 (BE):**
  - *direct*: Remove BE
  - *indirect*: Remove DE
  - *disconnected*: Add BE

## Strict Inspection Pair Targeting

- **Always target the exact track specified by the inspection pair** (e.g., K1→AB, K2→CD, K3→BE). Do not modify unrelated tracks.
- **Operation type depends on pre-press relationship**: Add the inspection pair's track if disconnected; remove it if direct. Never invert this logic.
- Verify the inspection pair's relationship state before applying any edit.


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Concrete examples of relationship-based track edits
---

## Rule Application Examples

### Direct Relationship (Remove inspection pair's track)
**Case**: K1 (AB) is direct
**Action**: Remove AB
**Validation**: A and B become disconnected

### Disconnected Relationship (Add inspection pair's track)
**Case**: K2 (CD) is disconnected
**Action**: Add CD
**Validation**: C and D become directly connected

### Indirect Relationship (Remove alternate track)
**Case**: K3 (BE) is indirect (connected via D)
**Action**: Remove DE
**Validation**: B and E become disconnected

## Common Failures
- Editing unrelated tracks (e.g., removing AC when CD is the inspection pair)
- Adding tracks that don't match the inspection pair (e.g., BC instead of CD)
- Failing to verify the new relationship after the edit

## File references/transition-rules.md

---
name: transition-rules
description: Button action rules based on pre-press relationships
---

# Button Action Rules

## K1 (AB)
| Pre-Press Relationship | Operation | Target Track |
|-------------------------|-----------|--------------|
| direct                  | remove    | AB           |
| indirect                | add       | AB           |
| disconnected            | add       | AB           |

## K2 (CD)
| Pre-Press Relationship | Operation | Target Track |
|-------------------------|-----------|--------------|
| direct                  | remove    | CD           |
| indirect                | add       | AD           |
| disconnected            | add       | CD           |

## K3 (BE)
| Pre-Press Relationship | Operation | Target Track |
|-------------------------|-----------|--------------|
| direct                  | remove    | BE           |
| indirect                | remove    | DE           |
| disconnected            | add       | BE           |


