# Infer a Checkout Promotion from Historical Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the promotion for one order under the current store’s ordered rules. A label is established if every legal rule list consistent with the verified evidence predicts that label for the target.

## Possible Strategies
Start with exact-profile matching: a confirmed historical outcome for the same six Boolean facts in the same store instance establishes the target label. If there is no such match, filter complete candidate rule lists using all verified confirmations and exclusions. Compare the surviving predictions for the target; the full rule list need not be unique.

Use structural checks to simplify the search. An all-true profile always takes the first branch; an all-false profile always takes the default. With only one false fact, at most one condition can fail because the conditions do not share facts, so the winner must be the first or second branch.

## Retrieved Lessons
`infer-ordered-promotion-rules` separates a condition being true from that condition winning. A rejected label might belong to a false condition, a condition that lost to an earlier match, or a default that was not reached. Keep the rejection as an outcome constraint rather than treating it as proof about a particular condition.

The supplied historical skills illustrate how to retain exact profiles. For this store instance, the summaries describe these constraints; check the underlying records when available:
- `OD-od01-h11`: With only first order, app, qualifying subtotal, and weekend true, exclude **Free shipping**.
- `OD-od01-h15`: With only membership and weekend true, exclude **Double points**.
- `OD-od01-h16`: With only first order and weekend true, require **CNY 20 off**.
- `OD-od01-h12`: With only app, qualifying subtotal, and weekend true, require **Free shipping**.
- `OD-od01-h13`: With only app, qualifying subtotal, and store brand true, require **CNY 20 off**.

These are constraints on whole profiles, not portable triggers. A skill title, keyword match, or reference to a missing record is not evidence of a profile or outcome.

## Execution Checklist
1. **Encode the target and each usable historical order separately.** Use `a` for zero prior completed orders; `b` for status **Member**; `c` for ordering through the app; `d` for a merchandise subtotal of at least CNY 200 before discounts and excluding shipping; `e` for at least one store-brand item; and `f` for Saturday or Sunday. A regular customer, a website order, and third-party brands only make `b`, `c`, and `e` false, respectively. The supplied target has only `d` and `f` true. Do not treat an unknown field as false.
2. **Record feedback on its own profile.** Correct feedback requires the submitted label. Incorrect feedback excludes only that label. Use summaries only when they explicitly establish the full profile, the feedback, and its applicability to the current instance. If a verified confirmation exactly matches the target profile and the evidence is consistent, use its label.
3. **Consider every legal rule list if no confirmation matches.** Partition the six facts into three ordered, disjoint groups of one to three facts. Their sizes must be a permutation of 1, 2, 3 or be 2, 2, 2. A singleton tests its fact; a larger group uses either AND throughout or OR throughout, with no negation. Assign **Double points**, **CNY 20 off**, **Free shipping**, and **No promotion** once each across the three branches and the default.
4. **Filter by predicted outcomes.** For each candidate and each verified profile, take the label of the first true condition, or the default if all three are false. Keep the candidate only if it reproduces every confirmation and avoids every excluded label on its own profile.
5. **Check agreement before choosing.** Evaluate the target under all survivors. If exactly one label is predicted, choose that exact allowed value. If multiple labels remain, use any available verified same-instance evidence that distinguishes them. If a single selection is mandatory and ambiguity remains, select only from the surviving labels and treat the choice as unverified. If no candidate survives, recheck the profiles, feedback, instance provenance, and candidate coverage before drawing any conclusion.

## Cautions
Do not transfer a label or exclusion to a near match. The supplied target differs from the Free shipping confirmation by app use and from the weekend CNY 20 off confirmation by first-order status and subtotal. Neither is a direct answer. Do not assume **No promotion** is the default, that a true condition necessarily wins, or that the number of surviving lists is a calibrated probability.

Current observations and environment feedback always override this skill.