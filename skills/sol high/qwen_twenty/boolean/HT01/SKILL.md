<trajectory_skill id="H01">
## Provisional hotel-selection skill

**H01:** With `a, d, e, f` true and `b, c` false, rule out **Hechuan Hotel**. Songting, Yunbo, and Qinglan remain possible; the record gives no basis to prefer one.

The default did not decide H01: each false condition needs at least one false fact of its own, and only two facts were false. Any of the three ordered conditions could still have been the first true one.

Apply the Hechuan exclusion only to this exact fact pattern. Hechuan could be the default or belong to a condition that was false or preempted in H01. For a different pattern, keep it in consideration unless further evidence rules it out.
</trajectory_skill>

<trajectory_skill id="H02">
## Provisional hotel-selection skill

When all six facts are false, **do not choose Hechuan Hotel**. In **H02**, no condition could fire, so the rejected Hechuan submission rules it out as this company’s default.

Songting Hotel, Yunbo Hotel, and Qinglan Hotel are all still possible defaults; H02 does not distinguish among them. Hechuan remains a conditional outcome, but H02 does not reveal which condition selects it or where that condition appears in the order.
</trajectory_skill>

<trajectory_skill id="H03">
## Provisional hotel-selection skill

- **H03:** For `b = c = true` and `a = d = e = f = false`, rule out **Hechuan Hotel**. Songting, Yunbo, and Qinglan remain possible; none is confirmed.
- Apply that exclusion when the full pattern matches. Do not extend it to every three-night train trip. H03 does not reveal whether a Hechuan condition was false, was preempted by an earlier match, or whether Hechuan was the default and a condition matched.
</trajectory_skill>

<trajectory_skill id="H04">
## Provisional hotel-selection skill

- **Confirmed (H04):** Choose **Hechuan Hotel** when `a, c, e, f` are true and `b, d` are false. The other hotels are ruled out for this exact pattern.
- **Ruled out by H04:** Hechuan cannot be the default. Each false condition needs a false fact of its own, so `b` and `d` cannot make all three conditions false. Neither `b` nor `d` can be required for Hechuan, though either could appear in an OR branch.
- **Still unresolved:** Hechuan could be first, second, or third. For example, `a AND f` could select it before or after the false conditions `b AND c` and `d AND e`. On a different fact pattern, keep all rules consistent with H04 in play; the observation does not establish which facts trigger Hechuan or which hotel is the default.
</trajectory_skill>

<trajectory_skill id="H05">
## Provisional skill: choosing the contract hotel

- **Choose Qinglan Hotel for an exact match to H05:** two travelers, a returning lead guest arriving by intercity coach, three consecutive nights, hotel arrival at 21:59 on check-in day, and an 08:59 meeting the next morning. H05 rules out the other hotels for this combination.
- **Keep the trigger and priority unresolved.** In H05, `a OR e` is true while `b AND c` and `d AND f` are false, so Qinglan could be the matching branch at any priority. Qinglan could also be the default: `a AND b`, `c AND d`, and `e AND f` are all false. These are examples of rules that fit H05, not established rules.
- **For a changed itinerary, don’t assume Qinglan still applies.** H05 establishes no individual fact as necessary or sufficient. Use new observations, ideally ones that change just one fact, to narrow the alternatives.
</trajectory_skill>

<trajectory_skill id="H06">
## Provisional hotel-selection skill

- **H06:** With `a, b, c, e, f` true and only `d` false, rule out **Hechuan Hotel** for that exact pattern. **Songting Hotel**, **Yunbo Hotel**, and **Qinglan Hotel** are all still possible; none was confirmed.
- **Only the first two branches could have won in H06.** The first wins unless `d = false` blocks it. If it does, the second condition contains only true facts and wins. H06 does not distinguish these explanations or establish where Hechuan is assigned.
- Reuse the exclusion for the same fact pattern, not for early arrivals in general. A matched case with only `d` flipped that confirms Hechuan would show that Hechuan is the first branch and that `d = false` blocked it in H06.
</trajectory_skill>

<trajectory_skill id="H07">
## Provisional skill: Contract hotel selection

- **Exact match (H07):** When `a`, `e`, and `f` are true and `b`, `c`, and `d` are false, rule out **Hechuan Hotel**. The other three hotels remain possible.
- **Keep both explanations open:** A condition could have fired (for example, `a` could be the first condition), or the default could have applied (for example, `a AND b`, `c AND e`, and `d AND f` would all be false). H07 does not identify the winning hotel or the rule order.
- **For a different profile:** Do not carry over the Hechuan exclusion. H07 does not establish which changes would alter the result.
</trajectory_skill>

<trajectory_skill id="H08">
## Contract hotel: provisional guidance

- **Match H08:** For `a=c=d=e=true` and `b=f=false`, rule out **Hechuan Hotel**. Songting Hotel, Yunbo Hotel, and Qinglan Hotel are all still possible; none is confirmed (H08).
- **Don’t use the default for this profile.** Only two facts are false, so at least one of the three conditions uses only true facts and must pass. H08 does not identify the first passing condition.
- **Keep Hechuan in play for other profiles.** It could be the default, belong to a condition that failed in H08, or belong to a later condition that passed but was overridden by an earlier one. H08 does not distinguish these explanations.
</trajectory_skill>

<trajectory_skill id="H09">
# Provisional skill: Qinglan Hotel

Choose **Qinglan Hotel** for the profile confirmed by **H09**: a solo returning guest arrives by high-speed train, stays three consecutive nights, reaches the hotel at 22:30 on the scheduled check-in date, and has a 09:30 meeting the next morning (`a=0, b=1, c=1, d=1, e=0, f=0`). Any rule that selects another hotel for this fact pattern is ruled out.

H09 does not establish why Qinglan won. It could be selected by a matching condition, such as `b` if that condition comes first, or it could be the default if the conditions are `a AND b`, `c AND e`, and `d AND f`. Use the confirmed result for the same fact pattern; if any fact changes, don’t assume Qinglan still wins or that it is ruled out.
</trajectory_skill>

<trajectory_skill id="H10">
## Provisional hotel-selection skill

**H10:** With `a, b, c, d, f` true and `e` false, rule out **Yunbo Hotel** for this exact pattern. Songting Hotel, Hechuan Hotel, and Qinglan Hotel all remain possible.

Only a condition that requires `e` can fail on this pattern. If the first condition does not require `e`, it wins; if it does, the second condition wins. The third condition and default cannot win on H10.

For future cases, keep both explanations open. If only `e` changes to true, the first condition wins, and Yunbo is possible only if it is assigned to that first condition and the condition required `e`. H10 does not establish that assignment or rule out Yunbo for other patterns.
</trajectory_skill>

<trajectory_skill id="H11">
## Provisional hotel-selection skill

- **H11:** For `a=0, b=1, c=1, d=0, e=1, f=1`, rule out **Songting Hotel**. Yunbo, Hechuan, and Qinglan remain possible; H11 does not favor any of them.
- Reject any proposed rule order that selects Songting for this exact profile. Songting could still belong to a condition that was false, a later condition that was preempted, or the default. Do not extend the exclusion to a different profile without more evidence.
</trajectory_skill>

<trajectory_skill id="H12">
## Provisional skill: Qinglan on group-only trips

- **Confirmed (H12):** When `f` is true and `a`–`e` are all false, choose **Qinglan Hotel**. The other hotels are ruled out for this exact profile.
- **Two explanations remain:** If `f` alone satisfies its condition, that condition maps to Qinglan. If `f` needs another fact to satisfy its condition, no condition fires and Qinglan is the default.
- **For future cases:** Don’t treat group travel as an automatic Qinglan rule. The all-false profile is untested and would distinguish these explanations: it maps to Qinglan only if Qinglan is the default. H12 does not establish condition order or the other hotel mappings.
</trajectory_skill>

<trajectory_skill id="H13">
## Provisional contract-hotel skill

Choose **Qinglan Hotel** when `b`, `d`, and `e` are true and `a`, `c`, and `f` are false. This exact fact pattern is confirmed by **H13**.

H13 rules out another hotel winning on that pattern, but not a later condition for another hotel also being true. Qinglan could have won on `b` alone or on `d AND e`, or it could have been the default after `a AND b`, `c AND d`, and `e AND f` all failed.

For a different fact pattern, keep those explanations open. H13 does not establish that any individual fact is necessary or sufficient for Qinglan.
</trajectory_skill>

<trajectory_skill id="H14">
## Provisional skill: Qinglan on the H14 pattern

Choose **Qinglan Hotel** when `e` is true and all five other facts are false. **H14** confirms that exact pattern and rules out the other hotels for it.

Qinglan could be the default, or it could be an explicit branch that `e` can trigger on its own. H14 rules out an explicit Qinglan branch that needs another true fact alongside `e`. It does not establish that `e` is necessary, or that Qinglan still wins when other facts are true.

If an all-false case is confirmed, use it to distinguish the alternatives: Qinglan would establish it as the default; a different hotel would establish Qinglan as the branch triggered by `e` in H14.
</trajectory_skill>

<trajectory_skill id="H15">
## Provisional hotel-selection skill

- **H15:** For `a=b=e=f=false` and `c=d=true`, rule out **Yunbo Hotel**. Songting Hotel, Hechuan Hotel, and Qinglan Hotel remain possible; none is confirmed.
- Keep any candidate policy that selects one of those three hotels for H15. Yunbo could be tied to a condition that was false or overridden by an earlier match, or it could be the default that was not reached. Do not rule out Yunbo for a different fact pattern just because `c` and `d` are both true.
</trajectory_skill>

<trajectory_skill id="H16">
## Provisional skill: When to choose Yunbo

Choose **Yunbo Hotel** when `b` and `f` are true and `a`, `c`, `d`, and `e` are false. **H16** confirms this exact pattern and rules out the other hotels for it. None of the four false facts can be a requirement for choosing Yunbo.

Don’t generalize to all train trips or all group trips. H16 is consistent with Yunbo being selected by `b` alone, `f` alone, either, both, or the default. The rule and its priority are still unresolved. Look for cases where only one of `b` and `f` is true, ideally with the other four facts unchanged.
</trajectory_skill>

<trajectory_skill id="H17">
## Provisional hotel-selection skill

**H17:** When only `b` is true, rule out **Songting Hotel**. Yunbo Hotel, Hechuan Hotel, and Qinglan Hotel are all still possible; none is confirmed.

This case could have matched the condition containing `b` if `b` is sufficient on its own. Otherwise, it reached the default. H17 does not distinguish those explanations or establish rule priority. Do not rule out Songting for other train itineraries with different facts.
</trajectory_skill>

<trajectory_skill id="H18">
## Provisional skill: Qinglan Hotel

**Confirmed (H18):** Choose Qinglan Hotel when only `b` and `e` are true (`a`, `c`, `d`, and `f` are false).

**Keep the rule open.** In H18, Qinglan could have won through a condition satisfied by `b` alone, `e` alone, either one, or both together. It could also have been the default. H18 rules out any policy in which a non-Qinglan condition fires first on that profile, but it does not rule out a later condition also being true.

For a different profile, don’t assume train travel or a first visit guarantees Qinglan. Look for cases with only `b` true, only `e` true, or all six facts false to narrow the alternatives.
</trajectory_skill>

<trajectory_skill id="H19">
## Provisional hotel-selection skill

- **Choose Qinglan Hotel for the exact fact pattern in H19:** `a` and `b` are true; `c`, `d`, `e`, and `f` are false. The other hotels are ruled out for this pattern only.
- **Keep both explanations open.** Qinglan may be the result of a matching condition, such as `a AND b`, or it may be the default if all three conditions are false—for example, `a AND c`, `b AND d`, and `e OR f`. If a Qinglan condition fired in H19, it had to include `a` or `b`; a condition requiring any of `c`, `d`, `e`, or `f` to be true could not have fired.
- **Do not generalize to changed facts.** H19 does not establish whether `a` or `b` alone is enough, whether both are needed, or which condition takes priority.
</trajectory_skill>

<trajectory_skill id="H20">
## Provisional hotel-selection skill

Choose **Hechuan Hotel** when `c`, `d`, and `e` are true and `a`, `b`, and `f` are false. **H20** confirms this exact profile and rules out the other hotels for it.

For a different profile, don’t assume that any one of `c`, `d`, or `e` is sufficient or necessary. H20 fits a single trigger such as `c`, a combined trigger such as `c AND d`, or Hechuan as the default if all three conditions were false. A Hechuan condition that requires `a`, `b`, or `f` to be true could not have fired in H20, but those facts could still affect the choice on other trips. The condition order remains unresolved.
</trajectory_skill>