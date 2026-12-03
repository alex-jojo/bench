# Infer the Checkout Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one allowed promotion by testing which ordered rule lists fit the current store’s evidence. A unique rule list is unnecessary if all valid lists predict the same label for the target order.

## Possible Strategies
Translate the target and historical orders into six Boolean facts. A verified confirmation for the exact target profile determines its label, provided it is consistent with the rest of the evidence. Otherwise, compare complete candidate rule lists: check each against all historical confirmations and exclusions, then compare their predictions for the target.

## Retrieved Lessons
The `infer-ordered-promotion-rules` skill separates a condition being true from that condition winning. A rejected label’s condition might have been false or might have lost to an earlier match. If the rejected label was the default, some condition must have matched. An all-true profile always takes the first branch; an all-false profile always takes the default. Because the conditions share no facts, each failed condition needs a different false fact. One false fact confines the winner to the first two branches; two false facts rule out the default.

The profile examples show why exact matching matters. For verified records from this store, H15 excludes Double points when only `b` and `f` are true; H11 excludes Free shipping when only `a`, `c`, `d`, and `f` are true; and H14 excludes No promotion when only `b`, `c`, and `f` are true. H12 confirms Free shipping when only `c`, `d`, and `f` are true, and H16 confirms CNY 20 off when only `a` and `f` are true. Use those constraints only when the record’s profile, feedback, and current-store provenance are established. A provisional title or peer link is not evidence.

## Execution Checklist
1. Encode the target and each usable historical order in the same fact order:
   - `a`: Zero prior completed orders.
   - `b`: Membership status is “Member”; “Regular customer” is false.
   - `c`: Order placed through the app; website is false.
   - `d`: Merchandise subtotal before discounts and excluding shipping is at least CNY 200, inclusive.
   - `e`: At least one store-brand item; third-party brands only is false.
   - `f`: Order placed on Saturday or Sunday.
2. Record each historical outcome against its exact profile. Correct feedback requires the submitted label. Incorrect feedback excludes only the submitted label. Keep observations independent and do not fill missing facts with false values.
3. Consider every ordered partition of the six facts into three groups of size one to three. A singleton is a test of that fact; for larger groups, consider both all-AND and all-OR. Use each fact exactly once. Assign Double points, CNY 20 off, Free shipping, and No promotion exactly once across the three branches and default.
4. Evaluate each candidate on every historical profile. Use the first true condition’s label, or the default if none is true. Discard any candidate that misses a confirmation or predicts a rejected label. If none survive, audit the fact encoding, label spelling, feedback polarity, and store provenance before drawing a conclusion.
5. Evaluate the target under every surviving candidate. If at least one survives and all agree, choose the shared label. If they disagree, check the available evidence for a verified profile on which the candidates make different predictions. If ambiguity remains and one choice is required, choose one of the surviving target labels and treat it as a forced choice, not a verified inference. The checkout answer consists of exactly one allowed label.

## Cautions
“No promotion” is not necessarily the default. Neither a confirmation nor a rejection on a nearby profile transfers to the target merely because several facts match. The target order by itself describes which facts are true, not how the store maps them to labels. Do not treat the number of surviving rule lists for a label as a probability without a justified prior.

Current observations and environment feedback always override this skill.