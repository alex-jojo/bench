---
name: infer-ordered-promotion-rules
description: |
  Combine confirmed and rejected outcomes for exact order profiles to infer an ordered promotion rule list or determine a target promotion without resolving the full list.
---

# Infer Ordered Promotion Rules

## Purpose
Use independent observations to narrow the possible rule lists for one store. Separate facts that make a condition true from the priority that lets it win, and preserve uncertainty where the evidence does not distinguish the alternatives.

## When to Use
Use when a store’s promotion rules are hidden but their structure and the feedback on prior submissions are known.

## Inputs / Expected Context
- Encode each order as six Boolean facts: `a` = zero prior completed orders; `b` = Member, not regular customer; `c` = ordered through the app; `d` = merchandise subtotal before discounts and excluding shipping is at least CNY 200; `e` = includes a store-brand item; `f` = ordered on Saturday or Sunday.
- The policy has three ordered conditions and a default. Each condition is a single positive fact or two or three positive facts joined by AND or OR. Each fact occurs exactly once across the three conditions.
- Assign the four labels once each to the three conditions and default: Double points, CNY 20 off, Free shipping, and No promotion.

## Workflow
1. **Build exact-profile constraints.** A confirmed submission requires its label; a rejected submission excludes only its label. Keep each observation tied to its six-fact profile. Use matching child skills as evidence for the current store, not as rules for other stores.

   Use the confirmed profiles to anchor predictions:
   - [reuse skill: OD-od01-h02 | when: the profile matches H02 | provides: a confirmed CNY 20 off anchor]
   - [reuse skill: OD-od01-h04 | when: the profile matches H04 | provides: a confirmed nondefault Double points anchor]
   - [reuse skill: OD-od01-h05 | when: only the subtotal fact is true | provides: a CNY 20 off anchor with trigger-or-default alternatives]
   - [reuse skill: OD-od01-h08 | when: the profile matches H08 | provides: a confirmed Double points anchor]
   - [reuse skill: OD-od01-h12 | when: the profile matches H12 | provides: a confirmed Free shipping anchor]
   - [reuse skill: OD-od01-h13 | when: the profile matches H13 | provides: a CNY 20 off anchor and the structure required for a default]
   - [reuse skill: OD-od01-h16 | when: the profile matches H16 | provides: a CNY 20 off anchor and first-order versus weekend comparisons]
   - [reuse skill: OD-od01-h17 | when: the profile matches H17 | provides: a CNY 20 off anchor without resolving membership versus subtotal]
   - [reuse skill: OD-od01-h20 | when: the profile matches H20 | provides: a CNY 20 off anchor without resolving first-order versus membership]

   Keep the other mixed-profile rejections as exclusions, not substitute labels:
   - [reuse skill: OD-od01-h01 | when: the profile matches H01 | provides: a CNY 20 off exclusion and a bound on the winning position]
   - [reuse skill: OD-od01-h07 | when: the profile matches H07 | provides: a CNY 20 off exclusion on a nondefault profile]
   - [reuse skill: OD-od01-h09 | when: the profile matches H09 | provides: a No promotion exclusion and a bound on the winning position]
   - [reuse skill: OD-od01-h11 | when: the profile matches H11 | provides: a Free shipping exclusion without identifying the winner]
   - [reuse skill: OD-od01-h14 | when: the profile matches H14 | provides: a No promotion exclusion without assuming a condition fired]
   - [reuse skill: OD-od01-h15 | when: the profile matches H15 | provides: a Double points exclusion and a contrast with H08]
   - [reuse skill: OD-od01-h18 | when: the profile matches H18 | provides: a CNY 20 off exclusion for filtering candidate lists]
   - [reuse skill: OD-od01-h19 | when: the profile matches H19 | provides: a CNY 20 off exclusion without attributing a cause]

2. **Use the rule structure to narrow branch positions.** All-true profiles always take the first branch; all-false profiles always take the default. Each failed condition contains at least one false fact, and no two conditions share a fact. Thus one false fact limits the winner to the first two branches, and two false facts rule out the default. With exactly three true and three false facts, reaching the default requires three two-fact ANDs, each pairing one true fact with one false fact.

   - [reuse skill: OD-od01-h03 | when: all six facts are true | provides: an exclusion for the first branch’s label]
   - [reuse skill: OD-od01-h06 | when: all six facts are false | provides: an exclusion for the default label]
   - [reuse skill: OD-od01-h10 | when: the weekend fact alone is false | provides: a Double points anchor limited to the first two branches]

3. **Combine the constraints over complete candidate lists.** Consider valid fact groupings, operators, branch orders, and label assignments. For each profile, take the first true condition or the default if none is true. Retain only lists whose outcomes satisfy every confirmation and rejection. Treat alternatives left open by an individual child as provisional: for example, H12 alone allows Free shipping to be the default, but H06 excludes that explanation.

4. **Decide the target or identify a useful comparison.** Evaluate the target profile under every surviving list. If all agree on the label, use it even if the lists differ. If they disagree, keep the possible labels open and look for a profile on which the survivors predict different labels. An all-false profile can distinguish competing defaults; a comparison that changes one fact can distinguish candidate conditions or priorities when it changes their predictions.

## Verification
Check that every surviving list uses all six facts exactly once, assigns distinct labels to the three branches and default, and reproduces every confirmed label without predicting any rejected label for its profile. If no list survives, recheck the fact encoding and feedback before drawing a conclusion.

## Constraints / Guardrails
Do not infer a different label from a rejection alone. A rejected conditional label may have been false or may have matched and lost to an earlier condition; a rejected default may simply not have been reached. Conversely, a confirmed outcome does not establish that any observed true fact is sufficient. A false fact cannot be mandatory for a winning condition, but it can appear as an alternative in a winning OR.

## Output
Return the target promotion when it is confirmed directly or shared by all surviving rule lists. Otherwise, retain the possible labels and identify a profile whose feedback could distinguish them. State a full rule list as established only when the evidence uniquely determines it.
