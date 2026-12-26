---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

- Encode the current order and each historical order as `a`–`f`: zero prior completed orders; Member status (not Regular customer); app checkout; merchandise subtotal of at least CNY 200 before discounts and excluding shipping; a store-brand item; and Saturday or Sunday. Keep each historical profile with its submitted option and terminal feedback. Leave undocumented facts unknown.
- Reuse a confirmed option directly only for a verified match on all six facts under the same store rules. Check the original order if any fact is missing. A confirmation establishes the outcome for that profile, not the condition or default that produced it; a rejection excludes only the submitted option for that order.
- When the policy is unknown, consider only policies with three ordered conditions using each fact exactly once. Each condition is one positive fact or two or three positive facts joined entirely by AND or entirely by OR. Map the four allowed labels one-to-one to the three conditions and the default. Take the first true condition, or the default only if all three are false. All-true profiles always reach the first condition; all-false profiles always reach the default. No label, including `No promotion`, is tied to a position by definition.
- Replay observations independently. Keep a candidate only if it reproduces every confirmed option and avoids each rejected option on its recorded order. For a partial profile, discard a candidate only if no completion of the known facts is consistent with that observation's feedback. Apply feedback directly to a branch's label only when the winning branch is known.
- If all surviving policies predict the same option for the current order, return its exact text even if the full policy is unresolved. If they disagree, return one of their predicted options without treating it as confirmed. If none survives, recheck fact extraction, policy constraints, and feedback; an empty set is not agreement.

## Store Evidence
Use the observations recorded for this store to guide the choice.

Where a profile says “only,” all unlisted facts are false. Otherwise, leave unspecified facts unknown.

- H01: Only `a` was false (two prior completed orders). The customer was a Member using the app, with a CNY 218 merchandise subtotal, a store-brand item, and Saturday placement. At least two conditions must be true, so the default did not apply. `CNY 20 off` was rejected for this order.
- H02: `CNY 20 off` was confirmed for the recorded order; the supplied summary does not specify the six-fact profile or establish a trigger.
- H03: All six facts were true: first order, Member, app, CNY 218 merchandise subtotal, store-brand item, Saturday. The first condition won, so the rejection rules out `CNY 20 off` in the first position.
- H04: `Double points` was confirmed. The six-fact profile is not supplied; check the original order before using it as an exact match.
- H05: `CNY 20 off` was confirmed when only `d` was true (the merchandise subtotal met the CNY 200 threshold). This does not establish a subtotal-only rule.
- H06: All six facts were false: two prior completed orders, Regular customer, website, CNY 86 merchandise subtotal, third-party brands only, Wednesday. The default won, so the rejection rules out `Free shipping` as the default.
- H07: Only `a`, `b`, `e`, and `f` were true: first order, Member, website, CNY 86 merchandise subtotal, store-brand item, Saturday. `CNY 20 off` was rejected; this does not identify the winning condition.
- H08: `Double points` was confirmed for a Member's Saturday order with a store-brand item (`b`, `e`, and `f` true). The other facts are unspecified, and none of those three facts is established as sufficient by itself.
- H09: Only `d` was false (the merchandise subtotal was below CNY 200). At least two conditions must be true, so the default did not apply. `No promotion` was excluded by the rejection, not by the fact that a condition won.
- H10: `Double points` was confirmed for an order with several true facts. The summary does not specify the full profile or distinguish a matched condition from the default.
- H11: Only `a`, `c`, `d`, and `f` were true: first order, app, merchandise subtotal of at least CNY 200, weekend. `Free shipping` was rejected.
- H12: `Free shipping` was confirmed. The full profile and trigger are not specified.
- H13: `CNY 20 off` was confirmed. The summary does not establish that meeting the CNY 200 merchandise subtotal threshold is sufficient by itself.
- H14: Only `b`, `c`, and `f` were true: repeat Member, app, CNY 86 merchandise subtotal, third-party items only, Saturday. `No promotion` was rejected.
- H15: Only `b` and `f` were true: two prior completed orders, Member, website, CNY 86 merchandise subtotal, third-party items only, Saturday. `Double points` was rejected.
- H16: `CNY 20 off` was confirmed. The summary does not establish that first-order status or Saturday placement is sufficient by itself.
- H17: `CNY 20 off` was confirmed for a Member's CNY 218 merchandise-subtotal website order (`b` and `d` true, `c` false). Neither membership nor subtotal is established as a standalone trigger.
- H18: Only `d`, `e`, and `f` were true: two prior completed orders, Regular customer, website, CNY 218 merchandise subtotal, store-brand item, Saturday. `CNY 20 off` was rejected.
- H19: Only `b` and `e` were true: two prior orders, Member, website, CNY 86 merchandise subtotal, store-brand item, Wednesday. `CNY 20 off` was rejected.
- H20: `CNY 20 off` was confirmed when only `a` and `b` were true: first order, Member, website, CNY 86 merchandise subtotal, third-party brands only, Wednesday.

## References
Consult a linked note when its description applies to the order.
