# Infer a Store’s Promotion from Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the promotion for a target order by testing which store policies fit the available feedback. The target label can be determined even if the full policy cannot.

## Possible Strategies
First look for a confirmed outcome on the target’s exact six-fact profile. If there is no such match, filter the legal policies against all usable feedback and compare their target predictions. Use structural shortcuts to narrow the search, but verify any deduction against the first-match rule.

## Retrieved Lessons
- `infer-ordered-promotion-rules` separates a condition being true from that condition winning. An all-true profile always takes the first branch; an all-false profile always takes the default. Each failed condition needs a distinct false fact, so one false fact limits the winner to the first two branches, and two false facts rule out the default. With exactly three true facts, the default is possible only if all three conditions are two-fact ANDs that each pair a true fact with a false one.
- The detailed records in `OD-od01-h02`, `OD-od01-h13`, and `OD-od01-h16` confirm **CNY 20 off** on their respective profiles: only `a,e,f` true, only `c,d,e` true, and only `a,f` true. These are confirmed outcomes, not confirmed triggers. In particular, H02 does not establish the label for an otherwise identical order that also meets the subtotal threshold: raising the subtotal could activate an earlier branch.
- `OD-od01-h01` excludes **CNY 20 off** when only `a` is false. `OD-od01-h14` excludes **No promotion** when only `b,c,f` are true. Neither rejection supplies a replacement label. Use these records only when they belong to the current store instance.

## Execution Checklist
1. **Normalize the target and each usable history row.** In `a,b,c,d,e,f` order, record whether the customer has zero prior completed orders, is a Member, ordered through the app, has a merchandise subtotal of at least CNY 200 before discounts and excluding shipping, has a store-brand item, and ordered on Saturday or Sunday. “Regular customer” makes `b` false; “Website” makes `c` false. For example, a first-time regular customer ordering through the website on Saturday with a CNY 218 merchandise subtotal and a store-brand item has `a,d,e,f` true and `b,c` false.
2. **Attach feedback to its own profile.** A confirmation requires the submitted label; a rejection forbids only that label. Combine constraints on identical profiles. An exact-profile confirmation determines the target label unless the evidence is inconsistent. A retrieval entry without a recoverable profile and outcome is not a profile constraint.
3. **Generate and filter legal policies if needed.** Partition the six facts into three ordered, disjoint groups of one to three facts. A singleton tests its one fact; every larger group uses either all AND or all OR. Assign the four allowed labels bijectively to the three branches and the default. For each history row, take the label of the earliest true branch, or the default if none is true. Discard any policy that misses a confirmation or predicts a rejected label.
4. **Check the target across survivors.** If every surviving policy predicts the same label, choose it. If none survive, recheck the fact encoding, record provenance, feedback polarity, and branch order. If survivors disagree, look for already available same-store evidence on a profile where they predict different labels. If a choice is still required, choose from the supported labels and treat it as a guess, not a deduction.
5. **Use the current label options.** The response is exactly one of **Double points**, **CNY 20 off**, **Free shipping**, or **No promotion**, using the spelling in the action space.

## Cautions
Historical submissions are independent observations, not previous attempts on the target. Do not transfer a store’s records to another instance or treat retrieval rank as evidence. A rejected conditional label may have matched but lost to an earlier branch. **No promotion** is an ordinary label and need not be the default. Do not treat the number of surviving policies per label as a calibrated probability without a justified prior.

Current observations and environment feedback always override this skill.