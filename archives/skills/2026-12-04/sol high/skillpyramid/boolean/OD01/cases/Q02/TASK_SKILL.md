# Infer Store Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Infer the promotion for a target order by finding all policies consistent with the current store’s evidence. The target label can be determined even when the full policy cannot.

## Possible Strategies
Use a confirmed outcome for an identical six-fact profile if it belongs to the same store policy. Otherwise, compare all valid policies against the available feedback and evaluate the target under every survivor. A rejected label for an identical profile is an exclusion, not an answer.

## Retrieved Lessons
- `infer-ordered-promotion-rules` separates a condition being true from that condition winning. An all-true profile always takes the first branch; an all-false profile always takes the default. Because failed conditions require distinct false facts, one false fact limits the winner to the first two branches, and two false facts rule out the default.
- The detailed summaries in `OD-od01-h13`, `OD-od01-h16`, and `OD-od01-h12` give confirmed outcomes for exact profiles: respectively, only c/d/e true → CNY 20 off; only a/f true → CNY 20 off; only c/d/f true → Free shipping. `OD-od01-h14` excludes No promotion when only b/c/f are true, and `OD-od01-h01` excludes CNY 20 off when only a is false. Use these constraints only if the records are verified to belong to the current policy. A title, similarity score, or nearby profile is not evidence.
- Do not inherit the claim that three true and three false facts require three two-fact ANDs for the default. If all three conditions fail, each must contain exactly one false fact. The groups can have sizes 1, 2, and 3, or 2, 2, and 2; a group with multiple facts must use AND in this case.

## Execution Checklist
1. **Encode the target and each historical observation separately.** In order a–f, record whether the customer has zero prior completed orders, is a Member, ordered through the app, has a merchandise subtotal of at least CNY 200 before discounts and excluding shipping, bought a store-brand item, and ordered on Saturday or Sunday. Regular customer makes b false. The example target has only c and e true; it is not the c/d/e confirmation.
2. **Record the feedback.** For each historical profile, require the submitted label if it was confirmed and exclude only that label if it was rejected. Use any exact-profile confirmation as a shortcut only after checking that the evidence is consistent.
3. **Cover every valid policy.** Partition the six facts into three ordered groups of size one to three, using each fact exactly once. Use a single positive fact for a singleton and either all AND or all OR for a larger group. Assign four distinct labels to the branches and default: Double points, CNY 20 off, Free shipping, and No promotion.
4. **Filter by first-match outcome.** On each historical profile, identify the first true condition or the default when all three are false. Keep a policy only if its outcome satisfies every confirmation and exclusion. As a shortcut, compute branch positions before assigning labels: each confirmation requires a label at that position, and each rejection forbids one there. Retain only assignments that use every label once.
5. **Check the surviving target labels.** If at least one policy survives and all survivors agree, choose the exact allowed label. If survivors disagree, the target is underdetermined by the evidence; an available same-store record on which they predict different labels may resolve it. If none survive, recheck fact encodings, store provenance, feedback polarity, and policy coverage. Do not present a forced guess as verified.

## Cautions
No promotion is a label, not necessarily the default. A rejected conditional label may have failed to match or may have matched but lost to an earlier condition. A confirmed outcome does not make any individual true fact sufficient, and changing one fact can change which branch wins. The current action space accepts only the four labels; it does not provide a way to query new profiles.

Current observations and environment feedback always override this skill.