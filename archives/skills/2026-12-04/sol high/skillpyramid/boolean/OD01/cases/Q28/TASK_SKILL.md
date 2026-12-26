# Infer a Store Promotion from Feedback

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose one allowed promotion for a target order. Distinguish a label determined by the evidence from a choice made because the task requires one.

## Possible Strategies
Normalize the target and historical orders into six Boolean facts. A verified confirmation for the exact target profile can establish its label without recovering the policy. Otherwise, filter valid rule lists against all verified feedback and compare their predictions for the target. The rule lists need not agree on any other profile.

## Retrieved Lessons
- **infer-ordered-promotion-rules:** Tie each confirmation or rejection to its exact six-fact profile. Evaluate the first true condition, not every condition that matches. Because the conditions share no facts, each failed condition needs a different false fact: one false fact limits the winner to the first two branches, and two false facts rule out the default. An all-true profile takes the first branch; an all-false profile takes the default.
- **OD-od01-h13, OD-od01-h16, and OD-od01-h12:** A confirmation establishes the outcome for the recorded profile, not which fact triggered it or whether it was the default. If exactly three facts are true and the default wins, the conditions must be three two-fact ANDs, each pairing a true fact with a false one.
- **OD-od01-h14 and OD-od01-h01:** A rejection excludes only the named label on that profile. A rejected conditional label may have failed its condition or lost to an earlier condition. “No promotion” can be assigned to a condition or the default.

## Execution Checklist
1. Encode every order in the same order: **a** = zero prior completed orders; **b** = status is “Member” (“Regular customer” is false); **c** = ordered through the app; **d** = merchandise subtotal before discounts and excluding shipping is at least CNY 200; **e** = includes a store-brand item; **f** = ordered on Saturday or Sunday. For the supplied target, only **b** is false, so at most the first two branches can win. That does not identify their labels.
2. For each usable historical record, verify current-store provenance, all six facts, the submitted label, and the feedback verdict. Require that label on a correct submission; forbid only that label on an incorrect submission. Treat retrieved summaries as leads unless their profile, verdict, and applicability to the current store are established. If verified feedback confirms the exact target profile and does not conflict with the evidence, use its confirmed label.
3. Otherwise, consider all ordered partitions of the six facts into three nonempty groups of size at most three. Use a single positive fact for a singleton and either all AND or all OR for each larger group. Assign the four allowed labels bijectively to the three branches and the default. For every verified historical profile, evaluate the conditions in order and use the default only if all fail. Keep only lists that satisfy every feedback constraint.
4. Evaluate the target under every surviving list. If the survivor set is nonempty and all predictions agree, the label is determined. If no lists survive, recheck the fact encoding, provenance, and feedback polarity; an empty set is not agreement. If predictions differ and a choice is required, prefer the label supported by the most distinct surviving policies, counting policies with identical predictions across all 64 profiles only once. This is a tie-breaking heuristic, not a probability estimate. If still tied or no defensible ranking remains, use the first eligible option in the presented order.
5. Provide exactly one allowed label: “Double points”, “CNY 20 off”, “Free shipping”, or “No promotion”. Do not present a forced choice as proven.

## Cautions
Do not transfer an outcome to a different fact profile merely because the orders look similar. Do not treat retrieval rank, peer links, provisional titles, or incomplete references as historical feedback. Do not infer priority from a label’s wording or assume that “No promotion” is the default.

Current observations and environment feedback always override this skill.