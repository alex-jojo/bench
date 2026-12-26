<trajectory_skill id="H01">
## Track-map skill

Use `inspection_pairs` to classify the pressed button’s assigned pair on the **before** map. A direct track takes precedence over any alternate route. Without a direct track, classify the pair as indirect if a route exists, or disconnected otherwise. Compare before and after as sets of undirected tracks, even if they are identical. Apply the supported edit and keep every other track.

**Supported edits from H01:**
- **K3 / BE direct → remove BE.** Step 1 lost only BE.
- **K2 / CD indirect → add AD.** In step 2, C–B–D connected C to D, and only AD appeared.
- **K1 / AB direct → remove AB.** In step 3, AB was present despite the alternate A–D–B route, and only AB disappeared.
- **K3 / BE indirect → remove DE.** In step 4, B–D–E connected B to E, and only DE disappeared.

K1 indirect, K2 direct, and all three disconnected cases are untested. H01 rules out one state-independent edit for K3 and shows that an edit need not target the inspected pair. It does not establish that K3 always removes a track: different edits in its disconnected case remain consistent with the evidence. No unchanged transition was recorded; an unchanged map alone would not identify the selected edit, since adding a present track or removing an absent one would have no visible effect.

H01 earned 1 by reaching the goal in four presses within the six-press budget. Reward measures episode success; the before/after comparisons establish individual effects, even in failed episodes.
</trajectory_skill>

<trajectory_skill id="H02">
## Track-edit skill — this instance only

Use `inspection_pairs` to classify the button’s assigned pair on the **pre-press** map. A direct track takes precedence over any alternate route; without a direct track, classify the pair as indirect if a route exists and disconnected otherwise. Compare before and after as sets of undirected tracks.

**Supported edits from H02:**
- **K3 (BE), indirect:** Remove `DE`. In step 1, B–C–D–E connected the pair, and only `DE` disappeared.
- **K2 (CD), direct:** Remove `AC`. In step 2, `CD` was present despite the alternate C–A–D route, and only `AC` disappeared.
- **K1 (AB), indirect:** Remove `CD`. In step 3, A–D–C–B connected the pair, and only `CD` disappeared.
- **K1 (AB), disconnected:** Add `AE`. In step 4, A and B were in separate components, and only `AE` appeared.

Apply the matching edit and keep every other track. An edit can leave the map unchanged if its target is already in the requested state; H02 had no unchanged transitions.

**Untested:** K1 direct; K2 indirect or disconnected; K3 direct or disconnected. For example, K3 adding `BE` when disconnected remains possible, but adding `BE` when indirect is ruled out by step 1. Don’t extrapolate an edit to an untested relationship.

H02’s reward of `0` means the goal wasn’t reached in four presses, not that the observed edits were invalid. After step 3 only `BE` was missing from the goal; step 4 added `AE` instead.
</trajectory_skill>

<trajectory_skill id="H03">
### Skill: Predict one press from the assigned pair’s relationship

Use `inspection_pairs` (`K1 → AB`, `K2 → CD`, `K3 → BE`). Before pressing, classify the assigned pair: **direct** if its track exists, **indirect** if it has a route but no direct track, and **disconnected** otherwise. Apply the observed edit for that button and relationship, keeping all other undirected tracks unchanged.

**Observed rules (H03):**
- Step 1: `K2`, **direct** (`CD` present) → remove `AC`.
- Step 2: `K1`, **disconnected** (`A` isolated) → add `AE`.
- Step 3: `K3`, **disconnected** (`B` and `E` in separate components) → add `BE`.
- Step 4: `K1`, **indirect** (`A–E–B`, no `AB`) → remove `CD`.

H03 earned reward `1` by reaching the goal in four of five allowed presses. The before/after maps establish the edits; the reward confirms goal completion.

**Limits:** H03 rules out a single fixed edit for `K1` and a rule that every button edits only its assigned track. `K1` direct, `K2` indirect or disconnected, and `K3` direct or indirect are untested. For `K2` and `K3`, the same edit or a different edit in those untested conditions remains possible.
</trajectory_skill>

<trajectory_skill id="H04">
### Provisional skill: predict one track edit

Treat tracks as undirected. Use `inspection_pairs` to classify the pressed button’s pair **before** the press: direct if its track exists, indirect if only a longer route exists, and disconnected if there is no route. Apply the matching edit below and leave every other track unchanged.

**Observed in H04:**
1. **K2 (CD), disconnected:** C was isolated → add `BC`.
2. **K3 (BE), indirect:** B–D–E connected the pair → remove `DE`.
3. **K2 (CD), indirect:** C–B–D connected the pair → add `AD`.
4. **K1 (AB), direct:** `AB` existed despite the alternate A–D–B route → remove `AB`.
5. **K3 (BE), disconnected:** E was isolated → add `BE`.

**Untested:** K1 indirect or disconnected, K2 direct, and K3 direct. Don’t assume these cases repeat a known edit or leave the map unchanged. H04 rules out a single state-independent edit for K2 or K3 and shows that a button can edit a track other than its assigned pair.

H04 earned **0** because the final map was missing `AB`, not because its individual transitions were invalid.
</trajectory_skill>

<trajectory_skill id="H05">
## Track-button skill for this instance

Treat the map as a set of undirected tracks. Before pressing a button, look up its assigned pair in `inspection_pairs`: classify it as **direct** if the track exists, **indirect** if only a multi-track route exists, or **disconnected** if there is no route. Apply the observed edit for that button and relationship, leaving every other track unchanged. The edited track need not be the inspected pair.

**Observed edits in H05** (presses numbered from 1):

- **K1 inspects AB:** Direct → remove `AB` (2); indirect via `A–E–B` → remove `CD` (6); disconnected → add `AE` (4).
- **K2 inspects CD:** Direct → remove `AC` (3); disconnected → add `BC` (7). Indirect was not tested: it could reuse a known edit or select a different one. An unchanged result is not ruled out for that branch.
- **K3 inspects BE:** Direct → remove `BE` (8), even though `B–C–E` also existed; indirect via `B–A–C–E` → remove `DE` (1); disconnected → add `BE` (5).

All eight before/after comparisons show one changed track. They rule out a single fixed edit per button regardless of relationship, but not an unchanged result when a selected addition or removal is already satisfied. H05’s reward of 1 confirms that press 8 reached the goal within budget; the individual map comparisons, not the reward, establish the edits.
</trajectory_skill>

<trajectory_skill id="H06">
## Track-map skill for this instance

Use `inspection_pairs` to classify the pressed button’s assigned pair on the **before** map: direct if its track exists, indirect if only a route through other stations exists, and disconnected otherwise. Compare maps as undirected track sets. Apply only the edit for that button and relationship; keep every other track unchanged.

**Supported edits (H06, in press order):**
1. `K3` (`BE`), **direct** → remove `BE`.
2. `K1` (`AB`), **direct** → remove `AB`.
3. `K2` (`CD`), **disconnected** (`C` and `D` are in separate components) → add `BC`.
4. `K1` (`AB`), **disconnected** (`A` is isolated) → add `AE`.
5. `K2` (`CD`), **indirect** (`C–B–D`, no `CD`) → add `AD`.

**Limits:** `K1` indirect, `K2` direct, and `K3` indirect or disconnected are untested. They could reuse a known edit or select a different one. The off-pair additions rule out a rule that buttons only edit their assigned tracks. No H06 press left the map unchanged; if a future press does, the unchanged map alone cannot distinguish adding an existing track from removing an absent one.

H06’s reward of `1` confirms the goal was reached within five presses. The individual map differences establish the edits; those differences are evidence even in a failed episode.
</trajectory_skill>

<trajectory_skill id="H07">
## Provisional skill: predict one button press

Treat the map as a set of undirected tracks (`AB` = `BA`). Use `inspection_pairs` to classify the pressed button’s pair **before** the press: direct if its track is present, indirect if it is absent but another path connects the pair, and disconnected otherwise. Apply the supported edit below and leave every other track unchanged.

- **K1 (AB):** Disconnected → add `AE` (H07 step 1: A was isolated). Indirect → remove `CD` (step 3: `A–E–C–B`).
- **K2 (CD):** Indirect → add `AD` (H07 step 5: `C–B–D`).
- **K3 (BE):** Direct → remove `BE` (H07 step 2). Indirect → remove `DE` (step 4: `B–C–E`).

**Untested:** K1 direct, K2 direct or disconnected, and K3 disconnected. Those cases could select an already-observed edit or a different one. No recorded press left the map unchanged, but that does not rule out an unchanged result in an untested case. The observed differences for K1 and K3 rule out a single relationship-independent edit for either button.

**Reward:** H07 earned 0 because the map after five presses was missing only the goal track `DE`, which step 4 removed. The failed attempt still provides evidence for all five edits.
</trajectory_skill>

<trajectory_skill id="H08">
## Track-map skill (provisional, this instance only)

Treat tracks as undirected. Look up the pressed button’s pair in `inspection_pairs` and classify it on the **before** map: direct if the track exists (even if another route exists), indirect if only a multitrack route exists, and disconnected otherwise. Apply the matching edit below and return the full track set, keeping every other track unchanged.

- **K1 → AB:** Direct → remove `AB` (H08 step 1, despite the alternate route A–D–B). Indirect → remove `CD` (H08 step 4, with AB connected via A–D–B).
- **K2 → CD:** Direct → remove `AC`, leaving `CD` present (H08 step 3).
- **K3 → BE:** Indirect → remove `DE` (H08 step 2, with BE connected via B–D–E). Disconnected → add `BE` (H08 step 5, with B in `{A,B,D}` and E in `{C,E}`).

**Untested:** K1 disconnected, K2 indirect or disconnected, and K3 direct. These cases could reuse a known edit or select a different one. H08 rules out a single fixed edit across all relationships for K1 and K3, and rules out edits being limited to the inspected pair. It does not establish a general rule for which track to edit.

Learn edits from consecutive map sets, even in failed episodes. An unchanged map alone would not identify the edit: an addition can target a present track or a removal an absent one. H08’s reward of 1 confirms that the goal was reached in five presses within the budget of seven; it does not identify the individual edits.
</trajectory_skill>

<trajectory_skill id="H09">
## Track-map skill for this instance

Treat tracks as undirected. Look up the button’s pair in `inspection_pairs` and classify it **before** the press: direct if its track exists (even with another route), indirect if only a longer route exists, and disconnected if there is no route. Apply the recorded edit for that button and relationship, leaving all other tracks unchanged. Adding an already-present track or removing an absent one leaves the map unchanged.

**Supported edits from H09** (presses numbered from 1):

- **K1 inspects AB:** direct → remove **AB** (press 2); indirect via A–D–C–E–B → remove **CD** (press 4).
- **K2 inspects CD:** direct → remove **AC** (press 1); disconnected → add **BC** (press 5).
- **K3 inspects BE:** disconnected → add **BE** (press 3); direct → remove **BE** (press 6), even though B–C–E also connected the pair.

**Untested:** K1 disconnected, K2 indirect, and K3 indirect. Don’t infer their edits from the other cases. H09 rules out a single fixed edit per button regardless of relationship, and shows that the edited track need not be the inspected pair.

**Reward:** H09 scored 0 because it did not reach the goal in six presses. After press 5, only **AE** was missing; press 6 removed the required **BE**, leaving both missing. The failure does not invalidate the observed edits or establish that **AE** cannot be added.
</trajectory_skill>

<trajectory_skill id="H10">
## Track-button skill

Use `inspection_pairs` to classify the button’s assigned pair **before** pressing: **direct** if its track exists, even if another route also exists; **indirect** if only a longer route connects the stations; **disconnected** if there is no route. Treat tracks as undirected. Apply the matching edit and leave every other track unchanged.

**Observed rules (H10, steps numbered from 1):**
- **K1 → AB:** Direct → remove `AB` (step 1, despite route A–C–D–B). Indirect → remove `CD` (step 3, route A–C–D–B). Disconnected → add `AE` (step 5).
- **K2 → CD:** Indirect → add `AD` (step 6, route C–A–E–B–D).
- **K3 → BE:** Direct → remove `BE` (step 7, despite route B–D–A–E). Indirect → remove `DE` (step 2, route B–D–E). Disconnected → add `BE` (step 4, E isolated).

The instance guarantees the same edit for the same button and relationship. **K2 direct and disconnected are untested**: either could share the observed edit or select a different one. H10 rules out a single fixed edit for K1 or K3 and rules out assuming that a button edits only its assigned pair.

Infer edits by comparing the before/after track sets, even in failed attempts. H10 had no unchanged transitions; an unchanged map would not by itself identify the edit, since adding a present track or removing an absent one leaves the set unchanged. H10’s reward of 1 confirms that the goal was reached in 7 of 8 allowed presses, not that each press was necessary.
</trajectory_skill>

<trajectory_skill id="H11">
## Provisional track-edit skill

Look up the button’s assigned pair in `inspection_pairs` and classify it **on the map before the press**: direct if its track exists, indirect if only a route through other stations exists, and disconnected if no route exists. Use the edit observed for that button and relationship under this instance’s fixed-rule premise. Apply it to the undirected track set and leave all other tracks unchanged.

- **K1 (`AB`)**: Disconnected → add `AE` (H11 step 3, A isolated). Indirect → remove `CD` (step 5, A–E–B). **Direct is untested**; neither the target track nor the edit direction is established.
- **K2 (`CD`)**: Direct → remove `AC` (H11 step 2). Disconnected → add `BC` (step 7, C isolated). Indirect → add `AD` (step 8, C–B–D).
- **K3 (`BE`)**: Indirect → remove `DE` (H11 step 1, B–D–E). Disconnected → add `BE` (step 4). Direct → remove `BE` (step 6).

Compare each before/after track set, even in failed attempts. An unchanged map would show no visible change, not necessarily no selected edit; H11 had no unchanged steps. H11’s reward of 1 confirms it reached `{AD, AE, BC, BD}` in eight presses. The individual transitions establish the observed edits and rule out a simple assigned-track toggle (for example, K3 removed `DE` in step 1), but they do not resolve K1’s direct case or establish rules for other instances.
</trajectory_skill>

<trajectory_skill id="H12">
### Provisional skill: Predict one track edit

Use `inspection_pairs` to classify the pressed button’s assigned pair on the **before** map. A track between the stations means **direct**, even if another route exists. Otherwise, the pair is **indirect** if a route exists and **disconnected** if none does. Apply the supported edit to the undirected track set and keep every other track unchanged.

**Observed rules in H12:**
- **K3 (BE), disconnected → add BE.** Step 1: `{AB}` → `{AB, BE}`.
- **K2 (CD), disconnected → add BC.** Step 2: `{AB, BE}` → `{AB, BC, BE}`. The edited track need not be the assigned pair.
- **K1 (AB), direct → remove AB.** Step 3: `{AB, BC, BE}` → `{BC, BE}`.
- **K3 (BE), direct → remove BE.** Step 4: `{BC, BE}` → `{BC}`.

The instance guarantees that the same button and relationship select the same edit. K3’s two observations rule out a state-independent edit, but do not establish that K3 toggles BE in the untested **indirect** case. Also untested: K1 indirect or disconnected, and K2 direct or indirect. No unchanged maps were recorded; an untested case could change the map or leave it unchanged by adding an already-present track or removing an absent one.

H12 earned **0** because it did not reach `{AE, BC, BE}` within four presses. That does not invalidate any recorded transition.
</trajectory_skill>

<trajectory_skill id="H13">
## Track-map skill (provisional, this instance)

Look up the button’s `inspection_pairs` entry and classify that pair on the **pre-press** map. A direct track takes precedence over any alternate route. Without a direct track, the pair is indirect if a path exists and disconnected otherwise. Apply the recorded edit for that button and relationship, leaving every other undirected track unchanged.

**Supported edits from trajectory H13:**

- **K1 inspects AB.** Direct → remove `AB` (step 1). Disconnected → add `AE` (step 4, when `{A,C,E}` and `{B,D}` were separate).
- **K2 inspects CD.** Disconnected → add `BC` (step 5, when C and D were in separate components). Indirect → add `AD` (step 6, with path C–B–D).
- **K3 inspects BE.** Direct → remove `BE` (step 2). Indirect → remove `DE` (step 3, with path B–D–E).

**Untested:** K1 indirect, K2 direct, and K3 disconnected. None can be assigned an edit from H13; an addition, a removal, or an unchanged map from a redundant edit remains possible. Every recorded press changed the map, ruling out a no-op for those recorded inputs. The off-pair edits also rule out assuming that a button edits only its assigned pair.

H13 reached its goal in 6 of 7 allowed presses (reward 1). The reward confirms the episode’s success; the before/after track differences establish the individual edits.
</trajectory_skill>

<trajectory_skill id="H14">
## Skill: Predict one track edit

Treat the map as a set of undirected tracks (`AB` = `BA`). Before pressing a button, look up its pair in `inspection_pairs`: K1 → `AB`, K2 → `CD`, K3 → `BE`. Classify the pair as **direct** if its track exists (even if another route exists), **indirect** if only a multi-track route exists, or **disconnected** if no route exists. Apply the supported edit below and return the full map, leaving every other track unchanged. Adding an existing track or removing an absent one leaves the map unchanged.

**Supported edits from H14** (step numbers are 1-based):

- **K1:** Direct → remove `AB` (step 3, despite the `A–D–B` route). Indirect → remove `CD` (step 5, with `A–D–B`).
- **K2:** Direct → remove `AC` (step 1). Disconnected → add `BC` (step 6, with `C` isolated).
- **K3:** Indirect → remove `DE` (step 2, with `B–D–E`). Disconnected → add `BE` (step 4, with `E` isolated).

The instance guarantees the same selected edit for the same button and relationship. **Untested:** K1 disconnected, K2 indirect, and K3 direct. Don’t assume these cases are no-ops or reuse another case’s edit. H14 rules out both a single fixed edit per button and a rule that edits only the inspected track.

H14 earned **0** because the six-press sequence ended with extra tracks `BC` and `BE` instead of exactly `{AD, BD}`. That does not invalidate the observed edits or show that another sequence could not reach the goal.
</trajectory_skill>

<trajectory_skill id="H15">
## Provisional skill: Predict one button press

Treat the map as a set of undirected tracks (`AB` = `BA`). From `inspection_pairs`, find the pressed button’s assigned pair and classify it on the **before** map: **direct** if its track exists, **indirect** if it has only a multi-hop route, or **disconnected** if it has no route. Use the edit observed for that button and relationship in this instance, and return the full map with every other track unchanged. Additions make tracks present; removals make them absent. Neither operation is a toggle.

**Supported edits from H15** (numbered by press; each was the only change):
- **K1 inspects AB:** direct → remove `AB` (step 2); indirect via A–E–B → remove `CD` (step 5).
- **K2 inspects CD:** direct → remove `AC` (step 3); disconnected with C isolated → add `BC` (step 6); indirect via C–B–D → add `AD` (step 7).
- **K3 inspects BE:** direct → remove `BE` (step 1); disconnected → add `BE` (step 4).

**Untested:** K1 with disconnected AB and K3 with indirect BE. K3 might also add `BE` in the indirect case, but a different edit remains possible. H15 rules out a single fixed edit per button and rules out the idea that a button can edit only its assigned track. No recorded press left the map unchanged; that does not rule out an edit that leaves a different map unchanged.

H15 earned reward 1 by reaching the goal in 7 presses within its budget of 8. The reward describes the whole attempt; each before/after comparison supplies evidence for the edit, even in an attempt with reward 0.
</trajectory_skill>

<trajectory_skill id="H16">
## Skill: Predict a track edit from the assigned pair

Use `inspection_pairs` to look up the button’s pair. Classify it on the **before** map: **direct** if the pair has a track (even if another route exists), **indirect** if it has only a route through other stations, and **disconnected** if there is no route. Compare before and after as sets of undirected tracks. Apply the matching edit below, then return the complete map with every other track unchanged. Adding a present track or removing an absent one leaves the map unchanged; neither operation is a toggle.

**Observed edits in H16** (`+` adds, `−` removes):

- **K1 (AB):** direct → `−AB` (step 3); disconnected, with A isolated → `+AE` (step 5).
- **K2 (CD):** disconnected, with C isolated → `+BC` (step 6); indirect via C–B–D → `+AD` (step 7).
- **K3 (BE):** direct, despite the alternate B–D–E route → `−BE` (step 1); indirect via B–D–E → `−DE` (step 2); disconnected, with E isolated → `+BE` (step 4).

The instance guarantees the same edit for the same button and relationship. **K1 indirect** and **K2 direct** are untested, not ruled out or known to leave the map unchanged. All seven recorded presses changed the map. K3’s different edits rule out a single state-independent edit for that button in this instance.

**Read reward separately.** H16 earned `0`: step 6 had every goal track but still had extra `BE`; step 7 added extra `AD`. The failed attempt still establishes the individual edits and does not rule out a different sequence reaching the goal within budget.
</trajectory_skill>

<trajectory_skill id="H17">
## Skill: Predict one track-button press

Treat the map as a set of undirected tracks (`AB` = `BA`). Look up the button’s inspection pair and classify it **before** the press: **direct** if its track exists, even if another path exists; **indirect** if only a multi-track path exists; **disconnected** if no path exists. Apply the matching edit below and keep every other track unchanged. An add makes a track present; a remove makes it absent. Neither is a toggle, and either can leave the map unchanged if the track is already in the requested state.

- **K1 inspects `AB`.** Direct → remove `AB` (H17 step 2, despite `A–C–B`); indirect → remove `CD` (step 6, via `A–E–B`); disconnected → add `AE` (step 4, with A isolated).
- **K2 inspects `CD`.** Direct → remove `AC` (H17 step 3, despite `C–B–D`); indirect → add `AD` (step 8, via `C–B–D`). Disconnected is **untested**: it could reuse either observed edit or select a different one.
- **K3 inspects `BE`.** Direct → remove `BE` (H17 step 7); indirect → remove `DE` (step 1, via `B–D–E`); disconnected → add `BE` (step 5, with E connected only to A).

These rules come from the before/after track differences and apply to the same button and relationship **in this instance**. The observations rule out both a fixed edit per button regardless of state and a rule that edits only the inspected track. All eight recorded presses changed the map, but that does not establish that every press must visibly change it.

H17 earned **0** because the goal was not reached within eight presses: step 5 added the required `BE`, step 7 removed it, and step 8 added the required `AD`, leaving only `BE` missing. The failed episode still provides evidence for each recorded edit.
</trajectory_skill>

<trajectory_skill id="H18">
## Skill: Predict one track edit

Treat the map as a set of undirected tracks (`AB` = `BA`). Use `inspection_pairs` to classify the button’s assigned pair **before** the press: direct if its track is present, indirect if only a longer route connects the stations, and disconnected if no route connects them. Apply the corresponding edit below and return the full map, leaving every other track unchanged. The edited track need not be the inspected track.

**Observed edits in H18** (presses numbered from 1):

- **K1 inspects AB:** direct → remove `AB` (press 2); disconnected with A isolated → add `AE` (press 3); indirect via A–E–B → remove `CD` (press 4).
- **K2 inspects CD:** direct → remove `AC` (press 1); disconnected with C isolated → add `BC` (press 5); indirect via C–B–D → add `AD` (press 6).
- **K3 inspects BE:** direct → remove `BE` (press 7); indirect via B–D–E → remove `DE` (press 8).

Use these edits for the matching button and relationship in this instance, as specified by the task. **K3 with BE disconnected is untested:** it could reuse an observed edit or select a different one. Press 8 rules out simply removing `BE` or leaving the map unchanged in the recorded indirect case; it does not resolve the disconnected case. No recorded press left the map unchanged. In future evidence, an unchanged map alone cannot distinguish adding an already-present track from removing an already-absent one.

H18’s reward of **0** means the goal was not reached within eight presses, not that its transitions were invalid. After press 7 the map still had extra `AD`; press 8 also removed the required `DE`.
</trajectory_skill>

<trajectory_skill id="H19">
## Track-map skill

Use `inspection_pairs` to classify the pressed button’s pair on the **before** map: **direct** if the pair has a track (even if another route exists), **indirect** if it has only a multi-track route, and **disconnected** if it has no route. Treat tracks as undirected. Apply the matching edit below and return the complete track set, leaving every other track unchanged.

**Observed edits in H19**, in press order:

- **Step 1 — K2 (CD), direct:** removed `AC`.
- **Step 2 — K1 (AB), disconnected:** A was isolated; added `AE`.
- **Step 3 — K3 (BE), indirect:** B–D–E was a route; removed `DE`.
- **Step 4 — K1 (AB), indirect:** A–E–C–D–B was a route; removed `CD`.
- **Step 5 — K2 (CD), disconnected:** C and D were in separate components; added `BC`.
- **Step 6 — K2 (CD), indirect:** C–B–D was a route; added `AD`.

Reuse these edits for the same button and relationship under this instance’s stated rule. H19 rules out a single state-independent edit for K1 or K2, and rules out assuming that a button edits only its assigned track. **K1 direct and K3 direct or disconnected are untested**: K3 might reuse the observed removal or select a different edit. An unchanged map could reflect adding an already-present track or removing an absent one; H19 had no unchanged presses.

H19’s reward of **1** means the goal was reached in six presses within budget. Infer edits from the before/after differences, not the terminal reward: a failed attempt can still contain informative transitions.
</trajectory_skill>

<trajectory_skill id="H20">
## Track-map skill

Look up the button’s assigned pair in `inspection_pairs` and classify it on the **before** map: **direct** if the pair has a track (even if another route exists), **indirect** if it has a route but no direct track, and **disconnected** if it has no route. Apply the matching edit below and return the full set of undirected tracks, leaving all other tracks unchanged.

- **K1 (`AB`)**: Disconnected → add `AE` (H20 step 3, `A` was isolated). Indirect → remove `CD` (step 5, `A–E–B`). Direct is untested.
- **K2 (`CD`)**: Direct → remove `AC` (H20 step 1, `CD` was present). Disconnected → add `BC` (step 6, `C` was isolated). Indirect → add `AD` (step 7, `C–B–D`).
- **K3 (`BE`)**: Direct → remove `BE` (H20 step 2). Disconnected → add `BE` (step 4, `B` and `E` were in separate components). Indirect is untested.

The observed edits apply to matching conditions in this instance. They rule out a single state-independent edit per button, but untested conditions could reuse a known edit or select a different one. None of the recorded presses left the map unchanged; that does not rule out an addition to an already-present track or a removal of an already-absent one on another map.

H20’s reward of **0** means the exact goal was not reached within seven presses. Step 6 had all the goal tracks but still had `BE`, and step 7 added `AD` without removing `BE`. The failed attempt still provides evidence for each recorded edit.
</trajectory_skill>