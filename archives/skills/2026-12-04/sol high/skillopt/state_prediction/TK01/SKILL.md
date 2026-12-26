

### Learn four-tank effects from every recorded opening
Within each instance, use observations from both successful and failed attempts. Group them by the opened valve and the comparison of its assigned pair in the **before** state: V1 compares A to B, V2 compares B to C, and V3 compares C to D. The case is HIGH if the left level is greater, EQUAL if they match, and LOW otherwise. For each of the four tanks, including tanks outside the assigned pair, intersect the candidate deltas in `{-1, 0, +1}` that satisfy `after = max(0, before + delta)` across observations of the same case. A zero-to-zero observation alone leaves both `-1` and `0` possible. Do not borrow effects from another case or instance.

### Predict the specified opening
Classify the supplied before-state and apply only the specified valve's matching effect once. Update all four tanks simultaneously, clamp each result at zero, and report the levels in `[A, B, C, D]` order. If every compatible effect yields the same clamped result, report it even if some deltas are unresolved. If multiple results remain possible, state the uncertainty rather than guessing.

### Check exact reachability only when asked to choose openings
Search over complete four-tank states within the remaining opening budget. Recompute the comparison from each simulated before-state, even when opening the same valve again. Prune a state if any tank's absolute gap from its goal exceeds the number of openings left; passing this check does not prove reachability. Prefer a verified path to the exact goal over a move that merely improves one tank. Do not treat an unresolved successor as verified, and replan from the actual state after each new observation.
