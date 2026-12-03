<trajectory_skill id="H01">
### Promotion skill: H01

For a repeat Member ordering through the app on a weekend, with a merchandise subtotal of at least CNY 200 and a store-brand item, **rule out CNY 20 off** (H01). Only first-order status is false, so at least two conditions are true and the default cannot apply. Double points, Free shipping, and No promotion each remain possible; none was confirmed.

Keep the rule order unresolved. If CNY 20 off belongs to the first condition, that condition must require first-order status, either alone or in an AND. Otherwise, CNY 20 off could belong to a later condition or be the default. H01 does not rule it out for other orders.
</trajectory_skill>

<trajectory_skill id="H02">
## Provisional skill: Recognize the H02 discount pattern

**H02 confirms CNY 20 off** for a first-time regular customer who ordered on the website, spent CNY 86 on merchandise, and included a store-brand item on Saturday. Use that label for future orders with the same promotion-relevant facts.

**What H02 rules out:** The winning condition could not have required membership, app use, or a subtotal of at least CNY 200. Those facts could still matter on other orders.

**What remains open:** First-order status, the store-brand item, and weekend timing could each be a trigger, or the discount could depend on a combination. It could also be the default if all three conditions failed. H02 does not establish which branch won or which condition takes priority when several match. For a different fact pattern, keep these alternatives open and look for observations that distinguish them.
</trajectory_skill>

<trajectory_skill id="H03">
### Provisional skill: Rule out one first-condition label

In **H03**, all six facts were true, so the first condition necessarily won. The rejected **CNY 20 off** label therefore cannot belong to the first condition, but it could still belong to the second, third, or default.

For future all-true orders in this store, exclude **CNY 20 off** without choosing among the remaining labels on H03 alone. For mixed-fact orders, keep it possible if the first condition fails. H03 does not reveal which facts belong to each condition or how they are joined.
</trajectory_skill>

<trajectory_skill id="H04">
### Provisional skill: Use H04 as a Double points anchor

**H04** confirms **Double points** for a returning member who ordered on the website on Saturday, spent CNY 218 before discounts and shipping, and bought a store-brand item. Use Double points again when those same condition values recur.

Double points is **not the default**: only first-order and app status were false, so at least one of the three disjoint conditions contained only true facts. Neither false fact can be required by the Double points condition, though either could be an alternative in an OR. H04 does not distinguish a membership-only trigger from a weekend-and-store-brand trigger, for example, or establish which condition takes priority.
</trajectory_skill>

<trajectory_skill id="H05">
## Provisional skill: CNY 20 off when only `d` is true

**H05 confirms CNY 20 off** for the pattern where only `d` is true. The other labels are ruled out for that pattern, not for other orders.

Two explanations fit H05: `d` was a standalone condition or part of an OR condition that awarded CNY 20 off; or `d` was part of an AND condition that did not fire, and CNY 20 off was the default. H05 does not establish the condition’s priority or what happens when other facts are true.

To distinguish these explanations, test an order with all six facts false. If it also gets CNY 20 off, that label is the default and `d` belongs to an AND condition. Otherwise, `d` triggered the promotion in H05, but standalone and OR remain possible.
</trajectory_skill>

<trajectory_skill id="H06">
## Use H06 to narrow the default

All six facts are false in **H06**, so no condition can fire and the order takes the default. The rejected submission rules out **Free shipping** as the default. **Double points**, **CNY 20 off**, and **No promotion** are all still possible defaults.

For future orders where no condition fires, exclude Free shipping. It must belong to one of the three conditions, but **H06** does not identify that condition or establish when it wins.
</trajectory_skill>

<trajectory_skill id="H07">
### Current-store skill: Use H07 to rule out, not to guess

For a first-time Member ordering Saturday on the website, with a CNY 86 merchandise subtotal and a store-brand item, **rule out CNY 20 off** (H07). The other three labels remain possible.

At least one condition had to match: each false condition would need to contain one of the two false facts (app order or subtotal of at least CNY 200), and neither fact can appear twice. So the default did not apply. CNY 20 off could still be the default, belong to a false condition, or belong to a later true condition that lost on priority. H07 does not identify the winning condition or establish what happens when any of these facts change.
</trajectory_skill>

<trajectory_skill id="H08">
## Double points: confirmed for H08’s profile

Use **Double points** for an order with the same profile as H08: a returning Member ordering on the website, below CNY 200, with a store-brand item on a weekend. H08 confirms this outcome and rules out the other labels for that exact profile.

The trigger is unresolved. Membership, store brand, weekend, or a combination could explain the result; Double points could also be the default if all three conditions failed. H08 rules out a Double points condition that *requires* a first order, app checkout, or a subtotal of at least CNY 200. It does not rule out those facts as alternatives in an OR condition. Don’t assume the result carries over when any fact changes.
</trajectory_skill>

<trajectory_skill id="H09">
## Provisional skill: H09’s below-threshold pattern

For a first-time Member ordering through the app on a weekend with a store-brand item and a subtotal below CNY 200, rule out **No promotion** (H09). **Double points**, **CNY 20 off**, and **Free shipping** are all still possible.

Only the subtotal fact is false, so at most one condition can fail. The winner is therefore the first or second condition, never the default. The winning condition may omit the subtotal fact or include it in an OR; it cannot require meeting the threshold. H09 does not establish which branch won or what happens on other below-threshold orders.
</trajectory_skill>

<trajectory_skill id="H10">
### Provisional skill: Narrow down the Double points rule

**H10 confirms Double points** for a Wednesday order with `a–e` true. The only condition that could fail on that order is `f` alone or an AND containing `f`. Since at most one condition can fail, Double points cannot be the third rule or the default. It is either the first rule, or the second behind a first rule that failed because `f` was false.

For future cases, keep both explanations open. The same order on a weekend would still earn Double points if it is the first rule, but would earn a different promotion if the first rule was skipped in H10. That comparison is untested: H10 shows that a weekend is not required for Double points, not that the day is irrelevant.
</trajectory_skill>

<trajectory_skill id="H11">
### Rule out Free shipping only for the H11 pattern

For a first-time regular customer ordering through the app, with a subtotal of at least CNY 200, only third-party brands, and a weekend order, rule out **Free shipping**. H11 tested this pattern at CNY 218 on Saturday; it does not identify which of the other three promotions applies.

H11 does not establish why Free shipping lost: its condition may have been false, an earlier condition may have taken priority, or Free shipping may be the default and a condition matched. Keep it possible for other fact patterns.
</trajectory_skill>

<trajectory_skill id="H12">
## Provisional skill: Free shipping on the H12 pattern

Use **Free shipping** when the six facts match H12: a repeat, non-member customer ordered through the app on a weekend, spent at least CNY 200 before discounts and shipping, and bought only third-party brands. **H12** confirms Free shipping and rules out the other outcomes for that pattern.

H12 rules out any explanation that makes first-order status, membership, or a store-brand item necessary for Free shipping. It does not establish that app use, the subtotal threshold, or weekend timing is sufficient on its own. A matching condition involving one or more of those facts could have won, or all three conditions could have failed and Free shipping been the default. Keep those alternatives open when any fact changes.
</trajectory_skill>

<trajectory_skill id="H13">
## CNY 20 off — provisional store skill

**H13 confirms CNY 20 off** for a repeat regular customer ordering through the app on a weekday, with a CNY 218 merchandise subtotal and a store-brand item.

For future orders, don’t treat any one of the app, subtotal, or store-brand facts as sufficient on its own. H13 fits a single-fact trigger, an AND of facts that were all true, or an OR with at least one true fact, provided no earlier rule wins. It rules out a winning condition that requires a first order, membership, or a weekend; those facts could still appear as OR alternatives or in other rules.

**The default is still possible.** If CNY 20 off was the default in H13, all three conditions must be two-fact ANDs, each pairing one true fact with one false fact. H13 doesn’t identify the pairings or the rule order.
</trajectory_skill>

<trajectory_skill id="H14">
## Provisional skill: H14 promotion

**H14** rules out **No promotion** for a returning member’s Saturday app order with a CNY 86 merchandise subtotal and no store-brand items. **Double points**, **CNY 20 off**, and **Free shipping** all remain possible for that exact profile.

Don’t infer that membership, app use, or Saturday triggered a promotion. A condition may have matched, or all three may have failed if each true fact was paired with a false fact in an AND condition. If **No promotion** is the default, at least one condition must have matched; if it is conditional, it did not win. Use this exclusion for matching profiles, but don’t carry it over to orders with different facts without more evidence.
</trajectory_skill>

<trajectory_skill id="H15">
## Provisional skill: Weekend website orders from members

**H15** rules out **Double points** for a returning member who orders on the website on Saturday, spends CNY 86, and buys only third-party brands. Only `b` and `f` are true. **CNY 20 off**, **Free shipping**, and **No promotion** remain possible; none is confirmed.

Do not generalize this result to all members or weekend orders. A Double points condition could have been false or overridden by an earlier match. Double points could also be the default, with a condition matching this order instead. A labeled order with all six facts false would identify the default; matched orders varying membership or weekend status would help distinguish their effects.
</trajectory_skill>

<trajectory_skill id="H16">
### Provisional skill: CNY 20 off

**H16** confirms **CNY 20 off** for a first-time regular customer ordering on the website on Saturday, with a CNY 86 subtotal and only third-party brands. Use that label for orders with the same fact pattern.

Only first order and weekend were true. Either could have triggered the discount, the rule could require both, or the discount could be the default. H16 rules out any other promotion **winning on this pattern**, but not a lower-priority condition matching. It also rules out a discount condition that requires membership, app ordering, a subtotal of at least CNY 200, or a store-brand item as a mandatory prerequisite.

To distinguish the remaining explanations, look for a first order on a weekday, a repeat order on a weekend, and a repeat order on a weekday, keeping the other facts unchanged.
</trajectory_skill>

<trajectory_skill id="H17">
## Provisional skill: CNY 20 off

Choose **CNY 20 off** when the order matches H17’s fact pattern: a returning member with a merchandise subtotal of at least CNY 200, ordering outside the app on a weekday with no store-brand items. **H17** confirms this outcome for that combination.

H17 does not identify the winning rule. A membership or subtotal singleton, an OR containing either, or the AND of both could have won. CNY 20 off could also be the default if all three conditions failed. A condition made up only of false facts, or an AND containing any false fact, could not have triggered on H17. For a different fact pattern, don’t assume membership or subtotal alone is sufficient, that both are required, or that either takes priority over another condition.
</trajectory_skill>

<trajectory_skill id="H18">
### Provisional skill: Use H18 as an exclusion, not a rule

**H18** rules out **CNY 20 off** for a repeat regular customer ordering on the website on Saturday, with a CNY 218 merchandise subtotal and a store-brand item. Double points, Free shipping, and No promotion are all still possible for that order; none was confirmed.

Keep both explanations open: a condition may have matched, or all three may have failed and the default applied. For future orders, use H18 to reject candidate rule sets that predict CNY 20 off for this fact pattern. Don’t infer that Saturday, the subtotal, or the store-brand item alone determines the promotion.
</trajectory_skill>

<trajectory_skill id="H19">
### Store promotion: use H19 as an exclusion

For a returning member who orders on the website on a weekday, spends under CNY 200, and includes a store-brand item, rule out **CNY 20 off** when the other facts match H19. The actual promotion is unknown; all three other labels remain possible.

H19 does not show whether the CNY 20 off condition was false, was true but overridden by an earlier condition, or was the default and not reached. Do not carry the exclusion over to a different fact pattern without more evidence.
</trajectory_skill>

<trajectory_skill id="H20">
## Provisional skill: CNY 20 off (H20)

Use **CNY 20 off** for the exact H20 profile: a first-time Member ordering on the website on a weekday, with a subtotal below CNY 200 and only third-party brands.

H20 does not establish that first-order or Member status is sufficient. The winning condition could be either fact alone, both joined by AND, or an OR containing either or both. A condition that requires app use, the subtotal threshold, a store-brand item, or weekend ordering could not have won on H20. The discount could still be the default if neither true fact made any condition true. Rule priority remains unresolved.

To narrow the possibilities, test an all-false order to identify the default, then vary first-order and Member status separately while keeping the other facts fixed.
</trajectory_skill>