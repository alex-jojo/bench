<trajectory_skill id="R01">
# Complete a local treated-core order

For a local order requiring `output:treat_core`, reuse it if it is in `starting_stock` and submit directly with `finish_work_order`. If starting stock has no listed outputs and at least one work unit is available, run `treat_core` once, then submit. That route takes **two calls and one work unit**. Skip inspections when the starting stock and processing response already establish what is available.

**Evidence:** Step 1 confirmed empty output stock and no completed operations. Step 2 successfully produced `output:treat_core` directly, and step 4 accepted it. The inspections at steps 1 and 3 were legal but unnecessary: the order succeeded in four calls against a recorded minimum of two.

**Scope:** The run rules out `form_core` or any other listed processing output as a prerequisite for `treat_core` under the recorded starting conditions. It does not rule out reliance on supplied raw stock or baseline resources, show whether later stations require the treated core, or establish any product or delivery acceptance rule. For other targets, verify their prerequisites rather than probing with processing calls: a missing input or repeated operation scraps the workpiece.
</trajectory_skill>

<trajectory_skill id="R02">
# Provisional skill: Complete a formed-core local order

When `output:treat_core` is supplied and `output:form_core` is missing, run `form_core` once, then submit with `finish_work_order`. Reuse the supplied output; skip inspections when starting stock and processing feedback already establish what is available.

**Evidence:** Step 1 found only `output:treat_core` and no operations completed on the order. Step 2 produced `output:form_core` in one work unit and retained the treated output. Step 3 confirmed that only `form_core` had run. Step 4 accepted the local order. The run succeeded but took four calls against a two-call minimum because of the two inspections.

**Limits:** Treated stock did not already satisfy the formed-core target. No other listed output was needed for forming or local acceptance in this state. The run does not show whether forming requires the treated output or can also succeed without it, nor does it establish the prerequisites for `treat_core` or other stations, or the acceptance rules for product or delivery orders. For other targets, use the applicable prerequisites and acceptance rule; do not probe by repeating processing or attempting it with missing inputs.
</trajectory_skill>

<trajectory_skill id="R03">
## Provisional skill: Activate a joint for a local order

For a local order requiring only `output:activate_joint`, reuse it if it is already available. Otherwise, on the supplied base stock, call `activate_joint` and then `finish_work_order`. Skip inspection when starting stock and processing feedback already establish what is available.

**Evidence:** Step 1 found no available outputs or completed operations. `activate_joint` succeeded at step 2, and step 3 confirmed it was the only completed operation and its output was the only one available. `finish_work_order` accepted the result at step 4. The run spent one work unit and used four calls; the reported minimum was two. The two inspections added calls without advancing the workpiece.

**Scope:** This rules out `output:shape_joint` or any other listed processing output being a prerequisite for activation on the recorded stock. It does not establish what shaping requires, whether shaping is downstream of activation or independent, or which outputs product and delivery orders require. Plan those orders from their own acceptance rules rather than treating activation alone as sufficient.
</trajectory_skill>

<trajectory_skill id="R04">
# Provisional skill: Complete a local shaped-joint order from supplied stock

When the local target is `output:shape_joint` and `starting_stock` already supplies `output:activate_joint`, call `shape_joint` once, then submit with `finish_work_order`. Reuse the supplied output rather than rerunning activation. Skip inspection when the stated stock and processing feedback already establish readiness.

**Evidence:** Step 1 confirmed activation was the only available output and no operations had run on this order. Step 2 successfully added `output:shape_joint` using one work unit. Step 3 confirmed shaping was the only operation performed, and step 4 accepted the local submission. The terminal report gives a two-call minimum; the two inspections made the successful run four calls.

**Limits:** Activated stock alone was sufficient to run shaping under the recorded conditions, ruling out any additional listed output as a prerequisite in that state. Shaping without activated stock was not tested: activation might be required, or shaping might have no prerequisite. The record does not establish how to produce activation, the dependencies of other stations, or product and delivery acceptance rules. For other orders, follow the stated target and submission tool, and run only missing operations whose prerequisites are available.
</trajectory_skill>

<trajectory_skill id="R05">
# Provisional skill: Complete `product-luma` from treated-core stock

When `product-luma` is the target, `finish_work_order` is the specified submission tool, and only `output:treat_core` is supplied, use the verified sequence: `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `finish_work_order`. Steps 1–4 produced four new outputs; step 5 accepted the product. The run used four work units and five calls, the recorded minimum. Reuse the supplied treated core; no inspection, calibration, tuning, or packaging was needed.

**What the run establishes:** Each station succeeded with only the supplied treated core and the outputs from preceding steps. Those are the possible prerequisites, not necessarily the required ones. For example, `form_core` did not require a joint output, but whether `activate_joint` could have run before `form_core` is untested. The observed order is safe for this stock; it is not proof that every step must follow that order.

**What remains unresolved:** Acceptance establishes that the final output set sufficed. It does not distinguish outputs checked directly at submission from outputs needed only as processing prerequisites, or show whether the treated core is needed at all—it was present throughout. For different stock or targets, work backward from the applicable acceptance rule, reuse available outputs, and do not guess at missing prerequisites: a repeat or an attempt with a missing input scraps the workpiece.
</trajectory_skill>

<trajectory_skill id="R06">
## Calibrated fixture: reuse stock and submit the local output

For a local order requiring `output:calibrate_bench`, reuse it if it is in `starting_stock`. Otherwise, with the recorded starting conditions and a work unit available, run `calibrate_bench` once, then submit with `finish_work_order`. Skip inspection when stock and processing feedback already establish the needed state. That is two calls from empty listed stock, or one if the output is supplied.

**Evidence:** Step 1 found no listed outputs. Step 2 produced `output:calibrate_bench` for one work unit. Step 3 confirmed calibration was the only completed operation, and step 4 accepted the local order. The run succeeded in four calls; the reported minimum was two. Both inspections were redundant in this case.

**Limits:** This rules out any other listed processing output being required before calibration or for this local acceptance under the recorded conditions. It does not establish dependencies among the other stations or product and delivery acceptance rules. Calibration could be a prerequisite, an acceptance requirement, both, or neither for those untested goals.
</trajectory_skill>

<trajectory_skill id="R07">
## Provisional skill: Complete `product-nova` without reprocessing stock

For the recorded `product-nova` order, with `form_core`, `calibrate_bench`, and `treat_core` outputs already supplied, use the verified sequence: `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `finish_work_order`. Steps 1–4 produced the four missing required outputs, and step 5 accepted the product. The terminal report confirmed the minimum of **five calls and four work units**. Neither inspection nor packaging was needed.

**Distinguish prerequisites from observed order.** Step 1 succeeded without a shaped joint, ruling out `shape_joint` as a prerequisite for `activate_joint` in this instance. Step 2 ran with activation already present, so shaping might require activation or might be independent of it; the reverse order was not tested. Likewise, steps 3–4 establish that assembly and tuning could run with the outputs then available, not that every available output was required. Acceptance without `package_unit` rules out packaging for this product target, not for other targets. The run does not identify which stocked outputs were direct acceptance requirements or how to produce them if absent.

**For future orders**, start from the stated target and stock. For a local order, aim for the named output and its missing prerequisites; for a product or delivery order, cover its own acceptance requirements. Reuse available outputs, reorder only operations known to be independent, and use the specified submission tool. Never probe a dependency by processing with a possibly missing input or by repeating completed processing: either can scrap the workpiece.
</trajectory_skill>

<trajectory_skill id="R08">
## Work-order planning: reuse stock and separate legality from necessity

Start with `starting_stock` and track the outputs reported after each successful call. Work backward from the target: a local order needs its named output, while a product or delivery order needs every output in its acceptance rule. Run only missing, prerequisite-ready operations, then use the specified submission tool. Skip inspection when the state is already known. Never probe a suspected dependency by processing: a missing prerequisite or a repeated operation scraps the workpiece.

**Verified delivery plan.** With `form_core`, `treat_core`, and `activate_joint` supplied, steps 1–6 succeeded in this order: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`. Delivery was accepted in the recorded minimum of six calls and five work units. None of the five new outputs could be omitted from a successful plan with that stock, but the run does not show which were checked directly at delivery and which were needed as processing prerequisites.

**Dependency limits.** Step 1 establishes that shaping was legal with only the three stocked outputs. Step 2 establishes that assembly was legal with those outputs plus the shaped joint, before calibration, tuning, or packaging. Thus calibration before assembly is ruled out as a requirement; calibration *before* assembly as a legal alternative remains untested. Shaping before assembly and tuning before packaging show legal orderings, not proven dependencies: the earlier output could be a prerequisite or be needed separately. No prerequisites for producing the three supplied outputs were tested.
</trajectory_skill>

<trajectory_skill id="R09">
# Product Nova: reuse stock and follow the verified route

For a `product-nova` order with **only `output:treat_core` supplied**, the verified minimum is **six work units and seven calls**:

`form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `finish_work_order`

Steps 1–6 each added its named output; step 7 accepted the product, and the terminal report confirmed all six new outputs were needed and the route was optimal. Reuse the treated core: it does **not** substitute for `output:form_core` on this order. No treatment, packaging, inspection, or `deliver` call was needed.

**What the order proves:** Activation succeeded before shaping (steps 2–3), and assembly succeeded before calibration (steps 4–5), ruling out shaping as an activation prerequisite and calibration as an assembly prerequisite in this state. The reverse orders were not tested. Tuning was required for acceptance: omitting the last processing step would leave every other output in place and contradict the seven-call minimum. The trace does not identify which other outputs are checked directly versus needed as processing inputs, or whether treated stock was itself required.

**For other starting stock or targets:** Plan from the outputs actually present and preserve all known prerequisites. Do not turn the successful sequence into a mandatory dependency chain or assume that Nova’s recipe applies to a local or delivery order. Run only missing required processing, never repeat an operation or probe with a missing input, and use the order’s specified submission tool.
</trajectory_skill>

<trajectory_skill id="R10">
## Provisional skill: Plan `product-nova` from available outputs

For a `product-nova` order from blank stock, reuse the verified minimum-call sequence: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `finish_work_order`. Steps 1–7 each produced their named output; step 8 accepted the product. The terminal report confirms seven newly required outputs, seven work units spent, and eight calls, the minimum. `package_unit` was absent throughout, ruling it out as a requirement for this acceptance or a prerequisite for any of these seven operations.

Treat the sequence as a verified order, not a dependency chain. Step 1 establishes that `treat_core` needs no listed processing output from blank stock. More generally, no step required an output first produced later. The reverse is untested: step 2 may require `treat_core` or be independent of it, and step 4 may require `activate_joint` or simply have followed it. The trace does not identify the exact input sets or distinguish direct acceptance requirements from outputs needed only as prerequisites.

For future orders, start from `starting_stock`, reuse available outputs, and perform only missing operations needed for the stated target and its prerequisites. Reorder only when the prerequisites are known to be satisfied; do not probe by processing, since missing inputs or repeated operations scrap the workpiece. Use the order’s specified submission tool. Do not carry the full `product-nova` sequence over to local or delivery orders without evidence that their targets require it.
</trajectory_skill>

<trajectory_skill id="R11">
# Plan from supplied outputs, not station names

For a local order, work backward from the named output and stop once it is available. For a product or delivery order, use its full acceptance rule instead. Count starting stock and completed outputs as available; run only missing operations whose prerequisites are all present, then use the specified submission tool. Do not probe prerequisites by attempting processing: a missing input or repeated operation scraps the workpiece.

**Formed-core order with an activated joint supplied.** Calibration succeeded at step 1, inspection at step 2 confirmed that the activated joint was present and only calibration had run on this order, and shaping succeeded at step 3. At step 4, `form_core` scrapped the workpiece for a missing prerequisite. Thus the activated joint, calibrated bench, and shaped joint were **not sufficient**, even though calibration and shaping were individually legal.

The reported minimum of **three calls** and **two new required outputs** imply that, from this stock, an optimal route makes one still-unidentified prerequisite output, runs `form_core`, and submits with `finish_work_order`. Neither calibration nor shaping belongs in that route. The evidence does not identify which of `treat_core`, `assemble_unit`, `tune_unit`, or `package_unit` produces the missing input, or whether `form_core` also requires the supplied activated joint.

The observed calibration-then-shaping order does not prove that shaping requires calibration or that reversing them is legal. No product or delivery acceptance rule was tested.
</trajectory_skill>

<trajectory_skill id="R12">
## Provisional skill: Plan from supplied outputs, not station names

For a local `output:shape_joint` order with `output:treat_core` already supplied, the recorded minimum is **three calls**: one prerequisite operation, `shape_joint`, then `finish_work_order`. Reuse the treated core as supplied. The trace establishes the length of the route, not which prerequisite operation to run.

- **Legal does not mean required.** `calibrate_bench` succeeded with only treated core in stock (step 1). Inspection confirmed those two outputs and only calibration completed on this order (step 2). `form_core` then succeeded with treated core and calibration available (step 3). This does not show that forming requires calibration or that either station requires treated core.
- **Ruled out for this stock:** Treated core, calibration, and formed core together were insufficient for `shape_joint`; the attempt permanently scrapped the piece for a missing prerequisite (step 4). Neither calibration nor forming can fill the sole prerequisite slot in the three-call route. The missing output’s identity and whether shaping needs treated core remain untested.

Use confirmed prerequisites rather than trial calls: inspection reports stock and completed operations, but a wrong processing attempt ends the order. Submit the named local output once available. This failed local order establishes no product or delivery acceptance rule.
</trajectory_skill>

<trajectory_skill id="R13">
# Plan assembly orders from the outputs on hand

For a local `output:assemble_unit` order, reuse starting stock and completed outputs. Work backward through the confirmed prerequisites, run only missing operations in a legal order, then submit with `finish_work_order`. Don’t probe prerequisites by attempting assembly: a missing input scraps the workpiece.

- **What succeeded:** From unprocessed stock, step 1 completed `activate_joint`, and step 2 completed `shape_joint`. This proves that order was legal, not that shaping requires activation. Step 4 completed `treat_core` before any core forming, so `output:form_core` was not a prerequisite for treatment in this instance. Which already-present joint outputs treatment requires remains unresolved.
- **What failed:** Step 3 completed `calibrate_bench` without increasing required-output progress. At step 5, assembly scrapped the workpiece for a missing prerequisite even though activated joint, shaped joint, calibrated bench, and treated core outputs were present. That set was insufficient; the failure does not identify the missing input.
- **What the counts establish:** The empty-stock minimum was six calls: five required processing outputs and one submission. Three required outputs were credited before assembly, leaving assembly itself and exactly one other required output. That missing assembly input was one of `output:form_core`, `output:package_unit`, or `output:tune_unit`; the trace does not distinguish them. Calibration is outside the minimum path for this local target.

No product or delivery acceptance rule was tested. Don’t assume that the assembly output alone satisfies a broader order.
</trajectory_skill>

<trajectory_skill id="R14">
# Provisional skill: Complete a local assembly order from treated-core stock

Reuse `output:treat_core` as supplied; it does not imply `output:form_core` is present. Run only missing operations whose inputs are available, then submit the local assembly output with `finish_work_order`. Never repeat processing or probe an uncertain prerequisite by running the station: an invalid attempt scraps the workpiece.

- **Activation can come first.** Step 1 produced `output:activate_joint` with only the treated core available. Shaping, calibration, and forming were not prerequisites for activation in this run. Whether activation needs the treated core was not tested.
- **Forming was legal; calibration was unnecessary.** Steps 2–3 successfully calibrated and then formed the core. Only activation and forming counted toward the required outputs. The terminal report gives four required new outputs and a five-call minimum including submission, leaving no room for calibration on the optimal route. The run does not establish whether forming needs activation or the treated core.
- **Do not assemble from the step-3 stock.** Step 4 scrapped the workpiece for a missing prerequisite despite activation, calibration, formed core, and treated core being present. The four-output count points to activation, forming, assembly, and one additional output. The trace does not identify that output: shaping, tuning, and packaging were all absent. Their names alone do not establish which is needed or when it can run.

This evidence is for the local assembly target with treated-core stock. No product or delivery acceptance rule was tested.
</trajectory_skill>

<trajectory_skill id="R15">
# Provisional skill: Plan a local tuning order

- **Reuse stock and completed outputs.** Work backward from the requested output and run only missing prerequisites. Never repeat an operation or try one with an unresolved prerequisite: either mistake can scrap the workpiece. Submit a local tuning order with `finish_work_order` once `output:tune_unit` is available.
- **Use the demonstrated prefix for blank stock.** Steps 1–5 succeeded in this order: `treat_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `form_core`. This is a legal sequence, not a proven dependency chain. Treatment worked without forming, and activation worked without shaping. Whether activation can run without treatment, or which other steps can be reordered, was not tested.
- **Resolve the missing tuning prerequisite before proceeding.** Step 6, `tune_unit`, scrapped the workpiece for a missing prerequisite despite 19 work units remaining before the call. The terminal report credited five of seven required new outputs and recorded an eight-call minimum including submission. Besides tuning itself, exactly one of `output:assemble_unit` and `output:package_unit` is therefore required for this blank-stock tuning order. The trace rules out tuning directly after the five-step prefix and rules out needing both stations for this local target, but does not identify which one is needed. Do not guess or run both as a hedge.

No product or delivery acceptance rule was tested.
</trajectory_skill>

<trajectory_skill id="R16">
# Work-order skill: reuse stock and verify prerequisites

Start from `starting_stock`. Work backward from the local target or from every output in the product or delivery acceptance rule. Run only missing operations, once each, with all inputs present. Reorder independent operations as needed, skip redundant inspections, and use the specified submission tool once the target is met. Do not probe prerequisites by attempting processing: a missing input scraps the workpiece.

**What the tuning run establishes.** With formed and treated core already supplied, steps 1–3 (`activate_joint`, `shape_joint`, `assemble_unit`) each succeeded and added a required output. That prefix was legal; it does not prove that each station directly requires the preceding station’s output. At step 4, `tune_unit` scrapped the workpiece for a missing prerequisite despite 21 work units remaining. The five outputs then present were insufficient for tuning.

**What remains unresolved.** The terminal diagnostic reports five new required outputs and a six-call minimum including submission. Beyond the three successful operations, that leaves tuning and exactly one of `calibrate_bench` or `package_unit`. The run rules out needing neither or both for this local order, but neither candidate was tried, so it does not identify which one tuning lacked. Resolve that dependency before acting rather than guessing. The run did not reach `finish_work_order` and does not establish any product or delivery acceptance set.
</trajectory_skill>

<trajectory_skill id="R17">
# Plan from available outputs

Reuse `starting_stock` and successful outputs. Work backward from the requested target, run only missing operations whose prerequisites are present, and reserve one call for the specified submission tool. Don’t probe a suspected dependency by processing: a missing prerequisite scraps the workpiece.

**Packaging evidence.** With `form_core` and `treat_core` supplied, steps 1–4 successfully ran `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit`. This proves that calibration was not needed for either joint operation and that tuning was not needed for assembly in that state. It does not show whether shaping needs activation, calibration needs either joint output, or tuning needs assembly. Keep the demonstrated order unless other evidence supports reordering.

**Don’t skip tuning.** At step 5, `package_unit` scrapped the workpiece for a missing prerequisite. `tune_unit` was the only other processing output absent, so the recorded assembly-ready state was insufficient without tuning. Other direct packaging prerequisites may already have been present. For the same stock and local target, the supported seven-call plan is steps 1–4, then `tune_unit` → `package_unit` → `finish_work_order`. The terminal counts support that plan, but the final three calls were not tested.

A local packaging order needs `output:package_unit`; this run does not establish any product or delivery acceptance rule. Use the applicable acceptance rule and submission tool for those orders.
</trajectory_skill>

<trajectory_skill id="R18">
## Provisional skill: Plan `product-luma` from supplied outputs

Reuse `starting_stock` and produce only the outputs missing for the stated goal. A local order needs its named output; a product or delivery order needs its full acceptance set. Use the specified submission tool only when that set is complete. Don’t probe prerequisites by processing: a repeat or a missing input can scrap the workpiece.

- **Supported order with an activated joint already stocked:** Step 1 completed `treat_core` with only `activate_joint` available, so forming is not a prerequisite for treatment. Step 2 completed `shape_joint` with the activated joint and treated core available. This establishes a legal order, not that shaping requires treatment or that either step requires the stocked joint. Step 4 completed `form_core` after calibration. The reported optimum rules out calibration as a required input here, so the fixed-input rules support forming immediately after steps 1–2, though that shorter sequence was not run.
- **Acceptance is separate from processing success:** Steps 1, 2, and 4 supplied three of four missing required outputs. Calibration succeeded at step 3 but added no required progress. The five-call minimum leaves room for exactly four processing calls and `finish_work_order`, so calibration is unnecessary for this order. Step 5 used the specified tool but was rejected and ended the order without scrapping it. Matching the minimum call count did not make the product qualify.
- **Still unresolved:** The fourth missing output is one of `assemble_unit`, `package_unit`, or `tune_unit`; none was tried, so the trace does not identify which one or its exact inputs. It also does not establish the inputs to `activate_joint` or whether its stocked output is itself an acceptance requirement. Don’t turn the observed order into a mandatory chain or carry the calibration exclusion over to other goals.
</trajectory_skill>

<trajectory_skill id="R19">
## Provisional skill: Plan from stock and submit only when ready

- **Reuse supplied outputs.** For a local order, work backward from the named output; for a product or delivery order, work backward from its acceptance requirements. Run only missing operations, once each, after their inputs are available. Use the specified submission tool. Skip inspection when stock and processing feedback already establish the state.
- **Use the observed sequence without mistaking it for a dependency chain.** With only `activate_joint` supplied, steps 1–5 successfully ran `treat_core` → `form_core` → `shape_joint` → `calibrate_bench` → `assemble_unit`. This rules out `form_core` as a prerequisite for `treat_core` in that state; the reverse order was not tested. Each success rules out a need for outputs still absent at that step, but does not prove that every output already present was required. In particular, the run does not establish which operations can be reordered or whether the supplied activated joint was a prerequisite.
- **Assembly was not enough for `product-nova`.** Step 6 used the specified `finish_work_order`, which rejected the product and ended the order without scrapping it. The terminal report credited five of six new required outputs and gave a seven-call minimum, including submission. With `activate_joint` supplied, that leaves exactly one of `tune_unit` or `package_unit` to produce in a minimum completion. Neither was tested: either remains possible, but the evidence rules out needing both for this recorded order. Do not submit at assembly or assume which remaining station is required.
</trajectory_skill>

<trajectory_skill id="R20">
# Provisional skill: Plan from available outputs

Count `starting_stock` as already available. For a local order, target only the named output and its missing prerequisites. For a product or delivery order, cover the full acceptance rule and its missing prerequisites. Run each needed operation once, in a legal order, then use the specified submission tool. Skip inspection when stock and processing feedback already establish the state. Don’t probe uncertain dependencies: a missing-input attempt can scrap the workpiece, and submission ends the order even if rejected.

**Supported delivery plan with `output:activate_joint` already stocked:** Steps 1–6 successfully ran `treat_core` → `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit`. Step 7 used the correct tool, `deliver`, but was rejected without scrapping the workpiece. The terminal report counted six of seven new required outputs; `output:package_unit` was the only missing one. Keep the successful prefix, add `package_unit`, then `deliver`. This is the inferred eight-call plan, matching the reported minimum; packaging and successful delivery were not observed.

**Dependency limits:** Step 1 succeeded with only the activated joint output stocked, ruling out a direct `form_core` prerequisite for `treat_core`; it does not show whether activation is required. Step 4 succeeded before calibration, and step 6 before packaging, ruling out those respective prerequisites. The observed order does not prove that treatment is required for forming, assembly for calibration, or calibration for tuning. Activation from unstocked conditions, packaging’s exact inputs, and which outputs are checked directly at delivery versus needed as prerequisites remain unresolved.
</trajectory_skill>