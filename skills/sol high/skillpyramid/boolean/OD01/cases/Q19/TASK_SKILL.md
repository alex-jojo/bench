# Infer the Current Store’s Checkout Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one allowed promotion for a target order under a hidden policy with three ordered conditions and a default.

## Possible Strategies
Encode each order as six Boolean facts. Use confirmed outcomes and rejected submissions to filter complete policies, then compare the surviving policies’ predictions for the target. A unique policy is not necessary: agreement on the target label is enough. A verified confirmation for the exact target profile can directly establish the label, provided it does not conflict with other current evidence.

## Retrieved Lessons
The `infer-ordered-promotion-rules` skill treats each historical record as a constraint on its exact six-fact profile. A confirmation requires the submitted label; a rejection excludes only that label. A rejected label may belong to a false condition, a true condition overridden by an earlier match, or an unused default.

For this store, the supplied evidence describes the following profiles. Letters shown are true; all omitted facts are false. Use these records only for the instance they describe.

- OD-od01-h11: `acdf` excludes Free shipping. This differs from the target on membership.
- OD-od01-h12: `cdf` confirms Free shipping. This does not make app use, subtotal, or weekend timing sufficient by itself.
- OD-od01-h14: `bcf` excludes No promotion.
- OD-od01-h01: `bcdef` excludes CNY 20 off.
- OD-od01-h15: `bf` excludes Double points. This was a website order, not an app order.
- The parent skill also gives these constraints: H05 `d` confirms CNY 20 off; H10 `abcde` confirms Double points; H06, with all facts false, excludes Free shipping.

## Execution Checklist
1. **Encode the orders.** Set `a` for zero prior completed orders; `b` for Member, not Regular customer; `c` for an app order; `d` for a merchandise subtotal of at least CNY 200 before discounts and excluding shipping; `e` for at least one store-brand item; and `f` for Saturday or Sunday. The supplied target is `abcdf`: third-party brands only makes `e` false.
2. **Build the evidence set.** Record the full profile, submitted label, and confirmation or rejection for each verified current-store observation. Combine constraints on identical profiles. Leave out references that do not establish both the full profile and the feedback.
3. **Enumerate legal policies.** Split the six facts into three ordered, disjoint groups of sizes 1, 2, and 3 in any order, or 2, 2, and 2. Use a single positive fact for a singleton and choose either AND throughout or OR throughout for each larger group. Count each within-group ordering only once. Assign the four distinct labels to the three condition slots and the default in every possible arrangement.
4. **Filter and verify.** For each candidate, use the label of the first true condition, or the default if all three are false. Keep it only if it predicts every confirmation and avoids every rejected label for the corresponding profile. As a sanity check, an all-true profile takes the first branch, an all-false profile takes the default, and a profile with only one false fact can reach only the first or second branch.
5. **Choose one label.** If the nonempty set of survivors agrees on the target, use that label. If no policy survives, recheck the fact encoding, record provenance, and feedback polarity. If survivors disagree, use any additional verified current-instance evidence that distinguishes them. When a single choice is required and disagreement remains, prefer the label predicted by the most surviving policies, breaking ties by the listed option order. This is a heuristic, not a verified conclusion. Return only one allowed label in its exact wording: Double points, CNY 20 off, Free shipping, or No promotion.

## Cautions
Do not transfer an outcome merely because two orders differ by one fact. Do not assume No promotion is the default or that a condition wins whenever it is true. The supplied records alone leave more than one target label possible; a forced choice does not establish the policy.

Current observations and environment feedback always override this skill.