# Infer Store Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which of four labels applies to a checkout order: Double points, CNY 20 off, Free shipping, or No promotion. Recovering the full rule list is unnecessary if the evidence fixes the target label.

## Possible Strategies
If the store supplies its rules, evaluate them in order and use the first true condition’s label. Use the default only if all three conditions are false. If the rules are hidden, enumerate all rule lists consistent with the public structure, filter them using verified same-store feedback, and compare the surviving predictions for the target.

## Retrieved Lessons
The main lesson from infer-ordered-promotion-rules is to keep a condition’s truth separate from its priority. A rejected conditional label may have been false or may have lost to an earlier match. A confirmed label identifies the outcome for that exact profile, not a sufficient trigger for other profiles.

The supplied historical records illustrate how to encode evidence. In `abcdef` order, with `1` meaning true:

- H01 (`011111`) excludes CNY 20 off; H14 (`011001`) excludes No promotion; H15 (`010001`) excludes Double points.
- H13 (`001110`) confirms CNY 20 off; H12 (`001101`) confirms Free shipping.

Use these records only for the store instance they describe. For another instance, build the constraints from its own feedback.

## Execution Checklist
1. Encode the target and each historical order with the same six facts:
   - `a`: zero prior completed orders.
   - `b`: membership status is Member; Regular customer is false.
   - `c`: ordered through the app; Website is false.
   - `d`: merchandise subtotal before discounts and excluding shipping is at least CNY 200, inclusive.
   - `e`: includes a store-brand item.
   - `f`: placed on Saturday or Sunday.
2. If the rules are hidden, consider every **ordered** partition of the six facts into three nonempty groups of one to three facts. A singleton is true when its fact is true. For each larger group, consider both AND (all facts true) and OR (any fact true). Assign the four distinct labels in every possible way to the three condition positions and the default. Treat rearrangements within one AND or OR group as the same condition.
3. For each candidate, predict every historical outcome using the first true condition or the default. Keep the candidate only if it predicts every confirmed label and never predicts a rejected label for that record’s profile. Combine constraints on identical profiles; do not merge profiles that differ on any fact.
4. Evaluate the target under every surviving candidate. If they all predict the same label, select that exact allowed value. If none survive, recheck the fact encoding, feedback polarity, store identity, and enumeration. If they disagree, the result is underdetermined. Additional verified feedback on a profile where candidates disagree may resolve it. If a choice is mandatory without more evidence, a label predicted by the largest number of distinct surviving lists is a fallback guess, not a verified result.

## Cautions
An all-true profile always takes the first condition; an all-false profile always takes the default. With just one false fact, at most one condition can fail because the fact groups are disjoint, so only the first two positions can win. These checks constrain positions, not labels by themselves. In particular, No promotion need not be the default.

Do not treat retrieval rank, keyword overlap, or a similar order as feedback. Candidate counts are not calibrated probabilities, and rejecting one label does not confirm any other label.

Current observations and environment feedback always override this skill.