# Infer Ordered Promotion Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the promotion for one order under a first-match store policy. When the policy is hidden, determine whether every legal policy consistent with the available evidence predicts the same label.

## Possible Strategies
If the current store’s policy is explicit, evaluate its conditions in order. If it is hidden or only partly known, use verified same-instance feedback to filter candidate policies. Seek agreement on the target label; recovering the entire policy is unnecessary.

## Retrieved Lessons
- **infer-ordered-promotion-rules:** Bind each confirmation or rejection to the exact six-fact profile it concerns. Separate a condition being true from that condition winning: an earlier true condition can take priority.
- **OD-od01-h14** and **OD-od01-h01:** An exclusion applies to its own profile, not to a similar order. Each failed condition requires a false fact, and conditions share no facts. With one false fact, only the first two branches can win; with two false facts, the default cannot win.
- **OD-od01-h12**, **OD-od01-h13**, and **OD-od01-h16:** A confirmed outcome can fit a single fact, a compound condition, or the default. Do not infer a trigger from the label alone. With exactly three true and three false facts, the default is possible only if all three conditions are two-fact ANDs, each pairing one true fact with one false fact.

## Execution Checklist
1. **Encode the target and any usable history.** In order, use `a` = zero prior completed orders; `b` = status is Member, not Regular customer; `c` = ordered through the app; `d` = merchandise subtotal before discounts and excluding shipping is at least CNY 200; `e` = includes a store-brand item; `f` = ordered on Saturday or Sunday. As a parsing check, a first-time Member’s Wednesday app order at CNY 86 with a store-brand item makes only `a`, `b`, `c`, and `e` true.
2. **Build exact-profile constraints.** Start each history profile with all four allowed labels: `Double points`, `CNY 20 off`, `Free shipping`, and `No promotion`. Correct feedback restricts that profile to the submitted label; incorrect feedback removes only the submitted label. Intersect constraints on identical profiles. Use retrieved case summaries as evidence only when their profile, feedback, and applicability to the current store are established.
3. **Evaluate or enumerate legal conditions.** For a hidden policy, distribute all six facts among three ordered groups. The group sizes are either 2/2/2 or a permutation of 1/2/3. Each fact appears once. A singleton tests that fact; each larger group uses either all AND or all OR, with no negations. For each profile, its winning position is the first true condition, or the default if none is true. As a sanity check, all true always takes the first branch and all false always takes the default.
4. **Apply the label constraints.** For each candidate condition list, intersect the allowed labels of the history profiles that reach each position. Retain only assignments that respect those sets, honor any explicit policy details, and use each of the four labels exactly once. Evaluate the target under every surviving assignment.
5. **Check the result.** A nonempty survivor set with one target label supports that exact allowed value. If survivors disagree, the evidence is insufficient; any additional same-store comparison is useful only if survivors predict different labels for it. If no candidate survives, recheck the fact encoding, feedback polarity, and store provenance before drawing a conclusion.

## Cautions
`No promotion` is an ordinary label, not necessarily the default. Retrieval rank, keyword overlap, and related-case identifiers do not verify feedback. Even ruling out the default position for a target does not rule out any particular label without evidence about the label assignment. If the interface requires a choice despite unresolved ambiguity, do not treat that choice as a verified inference or invent an abstention label.

Current observations and environment feedback always override this skill.