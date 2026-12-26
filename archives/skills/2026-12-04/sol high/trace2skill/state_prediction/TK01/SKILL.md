---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules

- Classify the requested opening and each recorded opening from its own before state, even for consecutive uses of the same valve. Compare A to B for V1, B to C for V2, and C to D for V3: HIGH if left > right, EQUAL if left = right, and LOW if left < right. Use only one-step observations from the current instance that match both the valve and case. Valid observations count whether the attempt succeeded or failed; goals, rewards, and remaining budgets do not establish effects. If none match, mark the case unobserved and leave all deltas possible rather than borrowing a rule.
- Check all four tanks. The assigned pair selects the case, not which tanks can change, and EQUAL does not imply no change. For each tank, retain every delta `d` in `{-1, 0, +1}` that satisfies `after = max(0, before + d)` across all matching observations. A `0 → 0` observation allows `-1` and `0`; look for matching evidence where that tank starts above zero. An unchanged positive level confirms `0`, and `1 → 0` confirms `-1`. If no delta fits a tank's observations, flag the conflict rather than forcing a prediction for that tank.
- Apply the retained deltas simultaneously for exactly one opening of the specified valve, flooring each result at zero. Cite the matching before → after observations and report all four levels in `[A, B, C, D]` order. Where every retained delta produces the same level, report that level as definite even if the delta remains unresolved. Otherwise, flag the uncertainty and list the possible levels if the evidence is consistent.
- Never substitute a different valve to reach a goal. Only if explicitly asked to choose a move, evaluate supported candidates from the current state and claim a goal match only when all four resulting levels are determined and equal the goal.
