# Complete skill directory

## File SKILL.md

---
name: q05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key Press Execution
When pressing a key (K1, K2, or K3), perform the following:
1. Identify both cards of the inspected color (B for K1, R for K2, G for K3).
2. Swap their positions in the queue, regardless of their current placement (both left, both right, or split).
3. Verify the queue changes; if no change occurs, the action is wasted.

### Position Verification and Rule Consistency
1. **Pre-action check**: Confirm target color's card positions (BOTH_LEFT/BOTH_RIGHT/SPLIT) using the current queue state.
2. **Rule consistency**: Each key-color pair (e.g., K2/R) applies the same rearrangement logic for identical position cases.
3. **Target validation**: Ensure actions affect only the key's assigned color; unintended swaps indicate rule misapplication.

### Core Strategies
- **Same-Half Prioritization**: When both cards of the assigned color are in positions 1-3 (BOTH_LEFT) or 4-6 (BOTH_RIGHT), move the leftmost card to the front first. This minimizes disruption to the remaining queue.
- **Split Case Handling**: For SPLIT cases (one card in 1-3, one in 4-6), prioritize moving the left card (in 1-3) to the front first to enable gradual alignment. Repeatedly applying the same key in SPLIT cases refines positions incrementally.
- **Key Order & Repetition**: Apply keys in the order K2 (R) → K3 (G) → K1 (B) for incremental progress. Repeating the same key after initial reordering resolves partial matches without disrupting progress.

### Strategic Prioritization
- **Split Colors First**: Address split cases (one card per half) first to simplify alignment. Pressing their key swaps cards directly, enabling systematic target alignment.
- **Key Consistency**: Use the same key for a color (e.g., K3 for G) to ensure predictable rearrangement patterns.

### Key-specific Case Handling
1. **Prioritize split cases** (one card in each half) for color alignment, as they require fewer steps to resolve.
2. Use keys in **sequential order** (K1 → K2 → K3 → K1...) to maintain consistent card movement patterns.
3. For each key, check the case (BOTH_LEFT/BOTH_RIGHT/SPLIT) before applying: 
   - K1 (Blue): Move one card from left to right half in split/BOTH_LEFT.
   - K2 (Red): Adjust positions in both-right/split for incremental alignment.
   - K3 (Green): Resolve split to both-right/both-left transitions systematically.

### Advanced Techniques
- **Both-Right Shift**: Move the left card of a BOTH_RIGHT color to the front to simplify complex rearrangements.
- **Target Stability**: Pressing a right-half target color rearranges non-target cards, maintaining progress toward the goal.
- **Consistent Rearrangement**: Split color-key pairs follow identical rules (e.g., K1/B in steps 3/5), ensuring predictable state transitions.


## Key Usage Enforcement

Use K1 (B), K2 (R), and K3 (G) for their assigned colors. Never skip a key unless explicitly confirmed safe. Monitor all card positions, prioritizing goal-critical cards like G29.

## Position Tracking Protocol
Record initial positions of all cards. Recheck positions after every action, focusing on cards required for the target configuration.

- [transition-patterns](references/transition-patterns.md)

- [transition-rules](references/transition-rules.md)

## File references/transition-patterns.md

## Split Case Priority
Split cases (one card per half) should be resolved first to simplify alignment. For example, K3 (Green) in split cases transitions to both-right/both-left, reducing complexity.

## Sequential Key Application
Alternate between K1, K2, and K3 to maintain controlled movement. K2 (Red) in both-right cases adjusts positions incrementally, while K1 (Blue) in split cases creates predictable splits.

## Case-Specific Rules
Each key has fixed behavior:
- K1 (Blue): Move left-to-right in split/BOTH_LEFT.
- K2 (Red): Adjust both-right/split positions.
- K3 (Green): Resolve split to both-right/both-left.

## File references/transition-rules.md

## Transition Rule Details
1. **Split Colors**: For colors split between halves, prioritize aligning cards to their respective halves before swapping.
2. **Target Tracking**: Note each color's exact target positions (e.g., B20 at 3) to avoid misplacement.
3. **Validation Check**: After each swap, confirm both cards of the color are in their intended half or position.

