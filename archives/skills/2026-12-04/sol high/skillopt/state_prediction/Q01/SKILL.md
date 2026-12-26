

### Learn rules by key and case
Classify the chosen key's case from the inspected cards' positions before the press. Record the exact before-and-after ID orders, including no-ops, under that instance's `(key, case)` pair. Compare which cards moved and which kept their relative order. Keep every plausible rule that fits the observations: one transition may look like a fixed-slot permutation even if the rule swaps the inspected cards or moves one of them. Treat untested pairs as unknown; evidence from another case or instance does not confirm the rule.

### Search for the exact target within budget
Search full card-ID orders for a shortest supported route that fits the remaining presses. Recompute the case from the queue before every simulated press, and match the entire ordered ID list against the target. Under a fixed model, skip known no-ops and cycles: they spend presses without improving reachability. Replan from the actual queue after each press rather than assuming the predicted result occurred.

### Probe only when the result can help you finish
If no supported route fits, prefer a plausible finishing press over a probe. Probe only when the result can distinguish plausible rules and guide a follow-up that still fits the budget. Do not press just to cover an untested case or reconfirm a known transition. With one press left, choose the action with the strongest evidence of producing the exact target immediately, not the one expected to get closest.

- **Consider setup moves.** A press can change the case for any key, including the one just pressed. Do not discard a move merely because it leaves more cards out of place; it may put a key into the case needed for a useful follow-up.
