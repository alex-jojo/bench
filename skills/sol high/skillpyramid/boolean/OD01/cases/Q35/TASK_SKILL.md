# Infer the Checkout Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the exact promotion label supported by the current store’s rules and historical feedback. The target label can be determined even when several different rule lists fit the evidence.

## Possible Strategies
- Use an exact-profile confirmation when available. Match all six Boolean facts, not just the most noticeable features of the order.
- Otherwise, enumerate legal rule lists, eliminate those that contradict the feedback, and compare the surviving predictions for the target.
- Use one-fact contrasts to simplify the inference. If two profiles differ in one fact and demonstrably have different winners, the condition containing that fact must change truth value. A positive OR condition cannot change if another fact in it is already true on both profiles.

## Retrieved Lessons
The infer-ordered-promotion-rules skill distinguishes a condition being true from that condition winning. All six facts true guarantees the first branch; all six false guarantees the default. With only one fact true, either that fact’s condition wins or the default applies, because no other condition can be true.

OD-od01-h15 and OD-od01-h16 show why otherwise similar Saturday website orders must be kept separate: H15 excludes Double points when only membership and weekend are true; H16 confirms CNY 20 off when only first order and weekend are true. OD-od01-h14 similarly excludes No promotion only for its returning member’s low-subtotal weekend app profile. These results do not transfer to a profile with different facts.

## Execution Checklist
1. Encode the target and each usable historical order separately:
   - **a:** Zero prior completed orders.
   - **b:** Membership status is Member; Regular customer is false.
   - **c:** Ordered through the app; Website is false.
   - **d:** Merchandise subtotal before discounts and excluding shipping is at least CNY 200, including exactly CNY 200.
   - **e:** At least one store-brand item; third-party brands only is false.
   - **f:** Ordered Saturday or Sunday.
2. Use actual same-store feedback or supplied summaries that state the profile, label, and feedback. A confirmation requires that label; a rejection excludes only that label for that profile.
3. Consider every ordered partition of the six facts into three disjoint groups: either three pairs or any ordering of group sizes one, two, and three. Use a single fact as-is; for each larger group consider both all-AND and all-OR. Assign the four distinct labels to the three positions and default in every possible order.
4. For each historical profile, take the label of the first true condition, or the default if none is true. Discard any list that misses a confirmation or predicts a rejected label.
5. Evaluate the target under the surviving lists. If at least one list survives and all agree, select that exact label: **Double points**, **CNY 20 off**, **Free shipping**, or **No promotion**. If no list survives, recheck the encoding and feedback. If lists disagree, look for additional verified same-store evidence that separates their predictions; do not treat a forced choice as a deduction.

**Worked check for the supplied instance:** The target has only **f** true. H16 confirms CNY 20 off on **a, f**. If the discount is the default, removing **a** cannot make any positive condition true, so the target still gets the discount. If the discount is conditional, the parent skill’s H05 confirmation on **d** alone means its condition must be **d** alone or an OR containing **d**. To also win on **a, f**, it must be an OR containing **a** or **f**. But H12 confirms Free shipping on **c, d, f**, while H11 excludes it on **a, c, d, f**. Adding **a** must change a condition’s truth value, so **a** cannot share an OR with the already-true **d**. The discount OR therefore contains **f**, and it is the only condition that can match the target. Both cases give **CNY 20 off**.

## Cautions
Do not treat missing facts as false, retrieval titles or peer links as feedback, or near matches as exact matches. A rejected label may belong to a false condition, a true condition that lost on priority, or an unreached default. No promotion is an ordinary label, not necessarily the default. The action space specifies label values only, not a command or a way to obtain new feedback.

Current observations and environment feedback always override this skill.