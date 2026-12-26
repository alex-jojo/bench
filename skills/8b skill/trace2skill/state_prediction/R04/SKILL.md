# Complete skill directory

## File SKILL.md

---
name: r04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

| Button | Track |
|-------|-------|
| K1    | AB    |
| K2    | CD    |
| K3    | BE    |

### Button Action Verification
1. Confirm the button's inspection pair defines the target track (e.g., K3 → BE)
2. Check if the track exists in the before state
3. Apply addition/removal only to the inspection pair's track
4. Ignore indirect effects (e.g., K3 adding DE) as they violate direct relationship rules

### Toggle Logic
When pressing a button:
- If the track exists: remove it
- If the track does not exist: add it
- All other tracks remain unchanged

### Critical Track Protection
Do not remove tracks essential to the goal (e.g., AB/CD) unless directly linked to the inspection pair's relationship. Prioritize additions over removals unless explicitly required by the pair's connection.

### Goal Track Preservation
Track all goal-required tracks (e.g., CD). Never remove a goal track unless a subsequent action explicitly re-adds it. Uncovered tracks cannot be achieved through allowed actions.

### Reference
See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed examples of how buttons modify tracks based on pre-press states.


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### K3 (BE) adds DE when AB, BC, CD exist
- Pre-state: AB, BC, CD
- Post-state: AB, BC, CD, DE
- Rule: If AB, BC, CD exist, pressing K3 adds DE

### K3 (BE) adds AC when AB, BC, CD, DE exist
- Pre-state: AB, BC, CD, DE
- Post-state: AB, AC, BC, CD, DE
- Rule: If AB, BC, CD, DE exist, pressing K3 adds AC

