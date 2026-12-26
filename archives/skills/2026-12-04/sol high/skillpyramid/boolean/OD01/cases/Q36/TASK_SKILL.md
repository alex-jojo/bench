# Infer the Store’s Checkout Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Choose the promotion for one target order. When the rules are hidden, determine whether the evidence fixes the target label without requiring a unique reconstruction of the policy.

## Possible Strategies
- **Explicit rules:** Evaluate the three conditions in order. Use the label of the first true condition, or the default label if all three are false.
- **Hidden rules:** Keep every legal policy consistent with the same-instance feedback. Evaluate the target under each surviving policy. Agreement on the target label is enough, even if the policies differ.

## Retrieved Lessons
- `infer-ordered-promotion-rules` ties each historical outcome to its exact six-fact profile. A confirmed label must win on that profile; a rejected label must not win on that profile. A condition can be true without winning if an earlier condition is also true.
- The retrieved case summaries report these constraints, with unlisted facts false: `OD-od01-h01` excludes **CNY 20 off** on `b,c,d,e,f`; `OD-od01-h14` excludes **No promotion** on `b,c,f`; `OD-od01-h13` confirms **CNY 20 off** on `c,d,e`; `OD-od01-h12` confirms **Free shipping** on `c,d,f`; and `OD-od01-h16` confirms **CNY 20 off** on `a,f`. Use these as evidence only if the summaries are established to concern the current instance. A similar order or a skill reference alone does not establish that scope.
- An all-true profile takes the first branch; an all-false profile takes the default. Each false condition needs a false fact, and conditions share no facts. Thus one false fact limits the winner to the first two branches, and two false facts rule out the default.

## Execution Checklist
1. Encode the target and each eligible historical order separately: `a` = zero prior completed orders; `b` = status is Member, not Regular customer; `c` = ordered through the app; `d` = merchandise subtotal before discounts and excluding shipping is at least CNY 200; `e` = includes a store-brand item; `f` = ordered on Saturday or Sunday. Exactly CNY 200 qualifies. Do not treat a missing field as false.
2. If an explicit policy is supplied, apply it directly. Otherwise, consider every ordered partition of the six facts into three nonempty groups of at most three facts. A singleton tests its fact directly; each larger group uses all AND or all OR. Assign the four distinct labels in every possible order to the three conditions and default.
3. For each candidate policy, compute the first-match outcome for each historical profile. Discard the policy if it disagrees with any confirmed label or predicts any rejected label on that profile.
4. Collect the target labels predicted by the survivors. One label means the result is determined. Multiple labels mean the result is undetermined; if more same-instance evidence is available, prioritize a profile on which the surviving policies disagree. No survivors means recheck the fact encoding, instance scope, and feedback interpretation before drawing a conclusion.
5. For a determined result, choose the exact allowed label: **Double points**, **CNY 20 off**, **Free shipping**, or **No promotion**. If the interface requires a choice despite unresolved ambiguity, a choice among surviving labels is a guess, not a verified result.

## Cautions
Do not assume **No promotion** is the default or infer branch priority from the number of true facts. Do not transfer an outcome to an order that differs by even one fact: that change can alter the first matching condition. Three true and three false facts do not force three two-fact AND conditions for a default outcome; a false singleton, a false two-fact condition, and a false three-fact condition can also exhaust the facts. The target order and public structure alone do not identify a label without a rule-to-label mapping or applicable historical evidence.

Current observations and environment feedback always override this skill.