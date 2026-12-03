<trajectory_skill id="CU01-R01">
# Provisional skill: Plan locked-component installations

Start from `starting_stock` and confirmed `available_outputs`. Reuse ready outputs, install only missing prerequisites for the requested goal, and reserve one call for `submit_installation`. Reorder only steps known to be independent. Don’t probe by installing: a duplicate or an unmet prerequisite voids the image. Inspect only if it resolves uncertainty about current outputs or resources; it costs a call but no work unit.

**Verified Export route from empty stock:** Runtime → Glyph → Font → Text → Layout → PDF → Export → submit. Each install succeeded and added its named output (steps 1–7); submission accepted the Export-only order (step 8). This used seven work units and eight calls. It is a working route, not a proven minimum.

**What the order establishes:** Runtime installed with no listed outputs ready, and Glyph installed with only Runtime ready (steps 1–2). Thus Font was not required before Glyph in this run. Whether Glyph needed Runtime, whether Font needed Glyph, and which earlier outputs the later installs actually needed remain untested. Treat each observed prefix as sufficient for the next step, not as proof of a dependency chain.

**Keep the goal narrow:** Preview, Print, Raster, and Screen were absent throughout, so none was required to install and deliver Export by this route. Their own prerequisites, shorter Export routes, and other orderings remain untested. A successful install confirms readiness; only the accepted submission confirms delivery.
</trajectory_skill>

<trajectory_skill id="CU01-R02">
## Provisional skill: Plan locked-component installations from the supplied stock

- **Reuse ready outputs.** Start from `starting_stock` and successful installs. Work backward from `required_output`, install only missing prerequisites and requested components, and order them by established dependencies. Reorder only steps known to be independent. Never reinstall a ready component or probe a guessed dependency with an install: either mistake can void the only image.
- **Use the replay as evidence of legal states, not a complete dependency graph.** Glyph installed with only Runtime supplied (step 1). Inspection confirmed those two outputs and only Glyph in the episode’s install history (step 2). Raster then installed successfully (step 3). This does not establish that Glyph requires Runtime or that Raster requires Glyph; neither omission was tested.
- **Treat the Export failure as a limit on that route.** With Runtime, Glyph, and Raster ready in the recorded sequence, Export voided the image for a missing processing prerequisite (step 4). That rules out this sequence as sufficient, but does not identify the missing prerequisite or show whether Glyph or Raster is necessary for Export. Raster’s unchanged process score does not settle its role.
- **Keep submission scoped to the request.** Submit once every requested output is ready; don’t install unrelated outputs. Inspection costs a call but no work unit, so use it only when state needs checking. The replay ended at installation failure, so it provides no empirical evidence about submission acceptance.
</trajectory_skill>

<trajectory_skill id="CU01-R03">
# Provisional skill: Install and submit Font

For a Font-only order with no ready outputs, the verified route is `install_runtime` → `install_glyph` → `install_font` → `submit_installation`. Steps 1–3 each completed and added the named output; step 4 accepted the image with Runtime, Glyph, and Font ready. This route used three work units and four calls, with no inspection.

**What the run establishes:** Runtime installed from empty stock. Glyph installed with only Runtime ready, so Font was not a prerequisite for Glyph in this run. Font installed with Runtime and Glyph ready, and no other components were needed for this delivery. The sequence shows sufficiency, not necessity: Glyph without Runtime and Font with either or both earlier outputs absent were not tested. Runtime could be a direct Font prerequisite, an indirect prerequisite through Glyph, or unnecessary for Font. A shorter route or a different order was not ruled out.

**How to apply it:** Reuse supplied and completed outputs; never reinstall a ready component. Install only missing outputs needed for the requested goal, and reorder steps only when their independence is established. Check the work-unit and call budgets, skip redundant inspection when the state is known, and submit once every requested output is ready. Do not probe uncertain prerequisites on the only image: a missing-prerequisite attempt voids it.
</trajectory_skill>

<trajectory_skill id="CU01-R04">
# Provisional skill: Install only what the work order needs

Treat `starting_stock` and successful installs as ready outputs. Reuse them rather than reinstalling. Plan only the missing installs needed for `required_output`, with prerequisites ready before each install. Reorder only known independent installs; don’t probe an uncertain prerequisite on the only image, because a failed install can void it.

- **Font from a Runtime-only image:** Step 1 produced `glyph_ready` with only `runtime_ready` supplied. Step 2 produced `font_ready` with Runtime and Glyph ready. This establishes a working install sequence, not that Glyph is mandatory or that Runtime is a direct Font prerequisite. Font directly from Runtime alone was not tested.
- **Stop at the requested output.** For the Font-only order, the demonstrated install route reaches readiness in two calls; submission would be the third. Step 3 successfully installed Text, but Font was already ready. No submission was attempted, so the episode neither confirms delivery nor shows that extra Text would cause rejection.
- **Don’t infer PDF readiness from Text readiness.** Step 4 voided the image with a missing-prerequisite failure despite Runtime, Glyph, Font, and Text all being ready. That rules out this set as sufficient for PDF under the recorded conditions; it does not identify the missing prerequisite or rule out PDF once it is supplied.
</trajectory_skill>

<trajectory_skill id="CU01-R05">
## Glyph installation: use the verified sequence, not an assumed dependency

For a `glyph_ready` order with empty starting stock and enough work units, the verified sequence is `install_runtime` → `install_glyph` → `submit_installation`. Runtime succeeded from empty stock (step 1). Inspection only confirmed that Runtime was the sole ready output and the only completed installation (step 2). Glyph then succeeded (step 3), and submission was accepted (step 4). With the same known starting state, omit the inspection: the verified route takes three calls and two work units.

Runtime was **sufficient** preparation, but the trace does not show it was **necessary**. Glyph might install directly from empty stock; that was not tested, so the three-call route is not a proven minimum. The trace does rule out any need for another listed component output for Glyph installation or acceptance on this route: none was supplied or installed.

For future orders, reuse ready outputs and install only missing components needed for the requested outputs. Reorder only installations known to be independently legal. Do not probe a suspected prerequisite by installing out of order: a missing prerequisite or duplicate installation voids the image. Submit once all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU01-R06">
## Skill: Reuse starting stock and stop at the requested outputs

Plan from `starting_stock` and successful receipts. Install only missing requested outputs and their supported prerequisites. Never reinstall a ready component or probe an uncertain prerequisite on the only image: either mistake can void it. Reorder installations only when they are known to be independent, and skip inspection when the current state is already clear.

- **Glyph from Runtime-only stock:** Step 1 produced `glyph_ready` with only `runtime_ready` supplied. This rules out any other listed installation being required for Glyph under those conditions. Whether Glyph can install without Runtime is untested.
- **Other successful steps:** Steps 2–4 installed Raster, Font, and Text in that order. Raster succeeded before Font or Text was ready, and Font succeeded before Text was ready. These successes establish that the recorded sequence was legal, not that its earlier components were necessary or that the sequence can be reversed.
- **Preview failure:** Step 5 voided the image for a missing prerequisite even though Runtime, Glyph, Raster, Font, and Text were ready and work units remained. That stock was insufficient for Preview. If prerequisites are readiness flags for other listed components, the missing input was among Export, Layout, PDF, Print, and Screen; the receipt does not identify which or how many.

For the same Glyph-only request and Runtime-only stock, the shortest plan under the stated submission rule is `install_glyph` → `submit_installation`. Steps 2–5 were outside the request. The episode failed on Preview, not on Glyph or a submission check: submission was never attempted.
</trajectory_skill>

<trajectory_skill id="CU01-R07">
# Provisional skill: Install and deliver Layout

For a Layout-only order with empty starting stock and no prior installations, replay the verified sequence: **Runtime → Glyph → Font → Text → Layout → submit**. Steps 1–5 each completed and added the named output; step 6 accepted the image. This used five work units and six calls, with no inspection. Export, PDF, Preview, Print, Raster, and Screen were absent throughout and were not needed for this delivery.

Treat the sequence as a **verified plan, not a proven dependency chain**. Runtime installed from empty stock (step 1), and Glyph installed with only Runtime ready (step 2), ruling out a requirement for Font to be ready before Glyph under these conditions. Font then installed with Runtime and Glyph ready (step 3), Text with those three ready (step 4), and Layout with all four ready (step 5). These successes do not show which earlier outputs were necessary. For example, Font-before-Glyph was not tested: Font might require Glyph, or the two might be independent once Runtime is ready. A shorter plan was not tested.

For future orders, count supplied and completed outputs as ready and never reinstall them. Install only missing components needed for the requested outputs, preserving known prerequisites and reordering only when independence is established. Inspect only when the current state or resources are unclear; do not probe dependencies with an installation that could void the image. Submit once all requested outputs are ready. The recorded acceptance shows that Layout could be delivered with its four supporting outputs still present; it does not establish acceptance for a different installation history or a different target.
</trajectory_skill>

<trajectory_skill id="CU01-R08">
# Provisional skill: Stop at the requested output

Reuse `starting_stock` and completed outputs. Install only missing prerequisites and requested components. Once all requested outputs are ready, submit rather than exploring unrelated installs. A duplicate install or a missing prerequisite can void the only image.

- **Layout from Runtime-only stock:** Steps 1–4 successfully installed **Glyph → Font → Text → Layout**. Glyph succeeded with only Runtime ready, so Font did not need to precede Glyph in this case. The sequence establishes a working route to `layout_ready`, not a minimal dependency graph: it does not show that Runtime was necessary for Glyph, that Glyph was necessary for Font, or that every earlier install was necessary for Text or Layout. Reversing Glyph and Font was not tested.
- **Stay within scope:** Raster succeeded at step 5, but Layout was already ready at step 4. For the same Layout-only order, use the demonstrated four installs and then submit (five calls, no inspection needed). The replay did not submit, so acceptance was not observed, and a shorter install route was not ruled out.
- **Preview remains unresolved:** At step 6, Preview voided the image for a missing prerequisite despite Runtime, Glyph, Font, Text, Layout, and Raster all being ready and work units remaining. That rules out this ready set as sufficient for Preview in the recorded conditions. It does not identify which missing output or combination was needed, or establish whether Raster itself was required. The terminal failure does not invalidate the earlier successful installs.
</trajectory_skill>

<trajectory_skill id="CU01-R09">
## Provisional skill: Install and submit PDF

- **Known-good path from empty stock:** Install Runtime → Glyph → Font → Text → Layout → PDF, then submit. Steps 1–6 each produced the named output, and step 7 accepted the PDF-only order. This path used six work units and seven calls, with no inspection.
- **What the order establishes:** Runtime installed from empty stock, and Glyph installed before Font, so Font was not a prerequisite for Glyph in this run. The reverse order is untested: Font might require Glyph, or they might be independent. More generally, each observed prefix was sufficient for the next install; the trace does not distinguish direct prerequisites from transitive or redundant inputs, or prove the path shortest.
- **Keep the plan scoped to the request:** PDF was accepted without Export, Preview, Print, Raster, or Screen. Those components were not needed under the recorded conditions; their dependencies and other delivery goals remain untested.
- **Reuse ready outputs:** Start from `starting_stock` and successful receipts. Install only missing outputs needed for the requested goal, preserving any prerequisite needed by another step. Reorder only when independence is established. Inspect only if current state or resources are unclear; it costs a call. Never probe by reinstalling or by attempting an install with a missing prerequisite: either can void the image. Reserve a call to submit once all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU01-R10">
## Provisional skill: Plan from confirmed prerequisites

Treat `starting_stock` and successful installations as ready outputs. Reuse them and install each missing prerequisite only once. Reorder steps only when they are known to be independent. Use inspection only when it resolves uncertainty about the current state; it costs a call and does not install anything.

- **Glyph and Raster were legal in the recorded order.** Step 1 installed Glyph with only `runtime_ready` supplied. Step 2 confirmed Glyph was the only installation so far. Step 3 installed Raster with Runtime and Glyph ready. This does not establish that Glyph requires Runtime or that Raster requires Glyph: neither installation was tried without those inputs.
- **Runtime, Glyph, and Raster were not enough for PDF in that state.** Step 4 attempted PDF with all three ready and work units remaining. It voided the image for a missing processing prerequisite. That rules out the recorded sequence as a complete PDF plan, but does not identify what was missing or show whether Glyph or Raster is necessary for PDF. Raster’s unchanged process score does not settle its relevance.

Build the shortest plan supported by known prerequisites for the requested outputs. Do not probe uncertain dependencies with an installation: a missing prerequisite or duplicate install voids the image. Submit once all requested outputs are ready. This run ended before submission, so it establishes no further acceptance condition.
</trajectory_skill>

<trajectory_skill id="CU01-R11">
## Provisional skill: Install and submit Preview

For a Preview-only order with empty stock, the observed successful route was **Runtime → Glyph → Font → Text → Screen → Preview → submit** (steps 1–7). Each installation completed, and submission was accepted on step 7. This used six work units and seven calls without inspection. Export, Layout, PDF, Print, and Raster were absent throughout, so none was needed for this delivery.

Use the sequence as a proven route for the recorded conditions, not as a complete dependency graph or a proven minimum. Each install succeeded with only the preceding outputs ready. Runtime therefore needed no other listed output in this run, and Glyph did not need Font. The reverse is unresolved: Font may need Glyph, or it may simply have followed it. Likewise, Screen's success after Text does not show that Text is required. Shorter routes and alternative orderings were not tested.

For future orders, start from `starting_stock`, reuse ready outputs, and install only missing components needed for the requested outputs. Reorder only when the steps are known to be independent. Do not probe with an install: a duplicate or missing prerequisite voids the image. Reserve a call for submission, and submit once all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU01-R12">
# Provisional skill: Plan Preview installation from ready outputs

- **Reuse starting stock and successful installs.** On the Runtime-only image, Glyph succeeded at step 1, Font with Runtime and Glyph at step 2, and Text with all three at step 3. These steps establish a legal prefix, not a complete dependency graph. Glyph did not need Font in this run; Font before Glyph was not tested. The run does not establish which of the ready inputs Font or Text actually required.
- **Do not attempt Preview from that prefix alone.** At step 4, with only Runtime, Glyph, Font, and Text ready and work units still available, Preview irreversibly voided the image for a missing prerequisite. This rules out that ready set as sufficient in the recorded conditions. It does not identify the missing prerequisite, establish whether one or several were missing, or show which additional installation would suffice. The partial process score does not resolve those questions.
- **Plan only the requested output and its prerequisites.** Install each needed missing component once, after its prerequisites are ready. Reorder only installations known to be independent. Inspect only if current state is unclear; inspection costs a call and reports state, not dependency rules. Submit once all requested outputs are ready. The replay ended before submission, so it provides no evidence of successful delivery.
</trajectory_skill>

<trajectory_skill id="CU01-R13">
# Install Print without risking the image

For a work order requesting `print_ready` from an empty image, the verified route is **Runtime → Glyph → Raster → Print → Submit**. Steps 1–4 each completed and added the named output; step 5 returned `publication_accepted`. This took five calls and four work units, with no inspection.

The sequence proves which inputs were **sufficient**, not which were **necessary**: Runtime installed from empty stock; Glyph installed with Runtime ready; Raster installed with Runtime and Glyph ready; Print installed with all three ready. None of the other listed components was installed or supplied, so none was required to install or deliver Print under these conditions. Shorter routes and different orders were not tested: the earlier outputs could be direct prerequisites, indirect prerequisites, or unnecessary for a later step. Five calls is a verified route, not a proven minimum.

For future orders, reuse ready outputs from `starting_stock` and successful installs. Install only missing outputs needed for the requested goal, in a supported order. Reorder steps only when their independence is established; don’t probe by reinstalling or by omitting a possible prerequisite, since either mistake can void the image. Reserve a call for submission and submit once all requested outputs are ready. Inspect only when it resolves uncertainty about state or resources; an `invalid_action_format` receipt does not change the installed state.
</trajectory_skill>

<trajectory_skill id="CU01-R14">
# Plan locked installations from confirmed prerequisites

Start with `starting_stock` and reuse outputs as they become ready. Work backward from `required_output`: install only missing prerequisites and requested components, once each. Reorder steps only when their independence is known. An inspection costs a call and reports current outputs and successful operations from this order, not the supplier’s earlier work. Submit once all requested outputs are ready.

**Observed legal steps.** With only Runtime supplied, Glyph succeeded (step 1); Raster succeeded with Runtime and Glyph (step 2); Font succeeded with those outputs plus Raster (step 3); and Text succeeded with those plus Font (step 4). Each recorded state was sufficient for its next successful step. Raster did not need Font or Text ready in this run, but Raster without Glyph and Font before Raster were not tested. Do not turn the observed sequence into a mandatory dependency chain.

**Observed failure.** Export voided the image at step 5 despite Runtime, Glyph, Raster, Font, and Text being ready and work units remaining. The receipt identifies a missing processing prerequisite: that state was insufficient for Export, but the record does not identify which prerequisite was missing or whether several were missing. It also does not establish that Print needs Export. Print was never attempted and no submission occurred, so the run establishes no successful delivery path.
</trajectory_skill>

<trajectory_skill id="CU01-R15">
## Raster installation — provisional skill

For a Raster-only order starting from an empty image, use the verified sequence: **Runtime → Glyph → Raster → submit**. Steps 1–3 each added the named ready output; step 4 accepted the image. This route used four calls and three work units. No other component was needed for installation or acceptance in this run.

Treat the sequence as sufficient, not as a proven minimal dependency chain. Runtime installed from empty stock, Glyph installed with only Runtime ready, and Raster installed with only Runtime and Glyph ready. The run did not test whether Glyph can install without Runtime, whether Raster can install without either predecessor, or whether Runtime is needed directly by Raster or only upstream. It also did not test submission with Raster supplied in stock.

For future orders, count supplied and completed outputs as ready. Install only missing components needed for the requested outputs, and reorder only steps known to be independent. Don’t probe dependencies by attempting a duplicate install or one with a missing prerequisite: either voids the image. Inspect only when readiness or resources are unclear, and submit once all requested outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU01-R16">
## Provisional skill: Reach Raster, then submit

Reuse `starting_stock` and successful outputs. Install only missing prerequisites for the requested output. Reorder steps only when their independence is known: a successful sequence shows what worked, not which steps were necessary. Duplicate installs and installs with missing prerequisites void the image, so don’t probe dependencies by attempting an uncertain install.

- **Known legal path:** With only `runtime_ready` supplied, steps 1–4 completed **Glyph → Font → Text → Raster**. Glyph did not need Font or Text in that state, and Raster became ready without Screen or PDF. The trace does not establish whether Runtime was necessary, whether any of those four installs could be omitted, or whether a different order would work.
- **Delivery:** For a Raster-only order, submit as soon as `raster_ready` is present. Submitting after step 4 would have followed the public instructions, but it was not tried, so acceptance and minimum call count were not demonstrated.
- **Don’t extend the goal:** Screen succeeded at step 5, but that does not show it needed Raster. At step 6, PDF voided the image for a missing processing prerequisite even with Runtime, Glyph, Font, Text, Raster, and Screen ready. That state was insufficient for PDF; the missing prerequisite was not identified. The terminal failure was from the PDF attempt, not a rejection of Raster at submission.
</trajectory_skill>

<trajectory_skill id="CU01-R17">
## Skill: Plan a Screen installation from known ready outputs

For the recorded empty image, **Runtime → Glyph → Font → Text → Screen → submit** is a verified route. Steps 1–5 each made the named output ready without voiding the image; step 6 accepted the Screen-only order. The route used five work units and six calls, with no inspection.

Treat the sequence as a **known legal order**, not a proven dependency chain or minimum. Runtime installed with no ready outputs, and Glyph installed before Font, ruling out `font_ready` as a prerequisite for Glyph under these conditions. Font before Glyph was not tested: Glyph might be required for Font, or the two might be independent once Runtime is ready. Likewise, Text was ready before Screen, but the trace does not establish which earlier outputs Screen requires directly, indirectly, or at all.

For future orders, reuse supplied and completed outputs, install only missing prerequisites and requested components, and reorder only steps known to be independent. A duplicate install or a missing prerequisite voids the image, so do not probe by installing. Submit once all requested outputs are ready. The accepted Screen order needed no Layout, Export, PDF, Preview, Print, or Raster installation; it does not establish the requirements for other targets or independently verify acceptance with pre-supplied Screen.
</trajectory_skill>

<trajectory_skill id="CU01-R18">
# Plan installations from confirmed prerequisites

Treat `starting_stock` and successfully installed outputs as ready. Work backward from `required_output`, install only missing prerequisites and requested components, and reorder only steps known to be independently legal. Never reinstall a ready component or use an installation to probe a dependency: either a duplicate or a missing prerequisite voids the only image. Inspect only if current state is unclear; it costs a call and reports state, not dependencies.

**Evidence from the Screen order:**
- **Steps 1–2:** Glyph installed with only Runtime ready; inspection confirmed both outputs and only Glyph as an in-order installation. Runtime was available, but whether Glyph requires it was not tested.
- **Step 3:** Raster installed with Runtime and Glyph ready. This establishes that combination was sufficient, not that either input was necessary. Installing Raster before Glyph was not tested.
- **Step 4:** Screen voided the image with `missing_processing_prerequisite` while Runtime, Glyph, and Raster were ready and work units remained. This rules out that set as sufficient for Screen in the recorded conditions. It does not identify the missing prerequisite(s) or establish which of the three ready outputs Screen actually needs.

Submit once every requested output is ready. This order requested only `screen_ready` and ended during installation, so it provides no evidence of a successful submission or any additional delivery condition.
</trajectory_skill>

<trajectory_skill id="CU01-R19">
## Text installation — provisional skill

- **Verified route from empty stock:** Install Runtime → Glyph → Font → Text, then submit. Steps 1–4 completed without voiding the image; step 5 accepted delivery of `text_ready`. This route used four work units and five calls, with no inspection. No other components were needed for this delivery, but the trace does not prove the route is minimal.
- **Do not mistake the sequence for a dependency graph.** Runtime installed from empty stock (step 1), and Glyph installed with only Runtime ready (step 2). That rules out Font as a prerequisite for Glyph in this case. Font installed with Runtime and Glyph ready (step 3), so Font-before-Glyph remains untested: Font might require Glyph, or the two might be independent once Runtime is ready. Text installed with all three ready (step 4); whether it needs each one, directly or indirectly, was not tested.
- **Adapt to the requested output and stock.** Reuse supplied and completed outputs. Install only missing components needed for the request, in a supported order, and submit once all requested outputs are ready. Don't probe dependencies by installing: a duplicate or missing-prerequisite attempt can void the only image. This trace does not establish dependencies for other targets.
</trajectory_skill>

<trajectory_skill id="CU01-R20">
## Provisional skill: Install only what the work order needs

Start from `starting_stock`, reuse ready outputs, and install only missing prerequisites and requested components. Never reinstall a ready component or probe an uncertain prerequisite on the only image: either mistake can void the order. Use `inspect` only if it resolves a state uncertainty; it still costs a call. Submit once every requested output is ready.

- **Text from Runtime-only stock:** Steps 1–3 successfully installed **Glyph → Font → Text**, producing `text_ready` without PDF or any other component. Glyph succeeded before Font, ruling out Font as a Glyph prerequisite under these conditions. Font-first was not tested, so Glyph and Font are not established as independent. The trace also does not isolate which of Runtime, Glyph, and Font are necessary for Text.
- **Stop at the requested output:** PDF was outside this Text order. At step 4, PDF voided the image for a missing processing prerequisite despite Runtime, Glyph, Font, and Text being ready. That set was insufficient for PDF; the receipt does not identify what was missing.
- **Separate readiness from acceptance:** For the same stock and target, the observed three installs followed by submission give a four-call plan under the public instructions. No submission occurred, so acceptance was not observed, and a shorter installation path was not ruled out.
</trajectory_skill>