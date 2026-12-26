<trajectory_skill id="R01">


### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rule**:  
To produce the `output:treat_core`, execute the `treat_core` tool directly. Observations confirm that this operation alone generated the required output when no prior processing existed in the starting stock. The successful submission via `finish_work_order` after `treat_core` validates this as a sufficient step for this task.

**Applicability**:  
This rule applies when the target is explicitly `output:treat_core` and no other dependencies (e.g., `form_core` or `calibrate_bench`) are mandated by the acceptance rules. The trajectory shows no evidence of required prerequisites for `treat_core` in this instance.

**Unresolved Cases**:  
- **Untested Possibility**: Could `treat_core` require prior steps (e.g., `form_core`) in other contexts? The evidence here does not rule this out, as the starting stock was unprocessed, and the acceptance rules for this task did not specify such dependencies.  
- **Evidence-Ruled-Out Possibility**: Operations like `calibrate_bench` or `shape_joint` were unnecessary here, as their outputs were not part of the acceptance rule or observed in this trajectory.  

**Alternative Explanations**:  
If the `treat_core` tool implicitly depends on unobserved prerequisites (e.g., a calibrated fixture), this would require further testing. However, the successful execution without such steps in this case suggests they are not required here.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core When Required Output Is Missing

**Supported Rule**:  
If the required output `output:form_core` is not present in the starting stock, the `form_core` processing step must be executed to produce it. This was confirmed in the trajectory, where `output:treat_core` was present initially but `output:form_core` was missing, necessitating the `form_core` operation.

**Applicability**:  
- **Observed Case**: The trajectory shows that when `output:form_core` was not in starting_stock, executing `form_core` completed the required output and allowed successful submission via `finish_work_order`.  
- **Untested Possibilities**: Other workflows (e.g., reusing `output:form_core` from prior steps or alternative processing chains) are not ruled out by this evidence.  
- **Unresolved Cases**: The trajectory does not test whether `form_core` is redundant if the output is already present, nor does it confirm dependencies between `form_core` and other tools (e.g., `treat_core`).  

**Constraints**:  
- A single example cannot establish an "always" rule. This skill applies only to scenarios mirroring the observed conditions.  
- Repeating `form_core` after completion would scrap the workpiece, per the "single-use processing" rule.  

**Preserved Alternatives**:  
- The order of independent operations (e.g., `inspect` before/after `form_core`) may vary.  
- Other tools (e.g., `tune_unit`, `package_unit`) are unrelated to this specific target and need not be considered here.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Activating the Joint for Target Output

**Supported Rules & Applicability**  
- **Observation**: In this instance, the `activate_joint` operation directly produced the required `output:activate_joint` without prerequisite steps. Inspection confirmed the output was available after activation, and submission succeeded.  
- **Rule**: For this specific target (`output:activate_joint`), the `activate_joint` tool is sufficient to fulfill the work order. No other operations (e.g., `form_core`, `treat_core`, `assemble_unit`) were required in this case.  

**Unresolved Cases & Alternatives**  
- **Untested Possibility**: Other workflows might require intermediate steps (e.g., calibrating fixtures or shaping joints) to enable activation, but this case did not involve such dependencies.  
- **Evidence-Ruled-Out**: Operations unrelated to joint activation (e.g., `package_unit`, `tune_unit`) were unnecessary here, as their outputs were not required for the target.  

**Constraints**  
- This rule applies only to the observed scenario. A single example cannot confirm universality; other contexts may demand additional steps or prerequisites.  
- Repeating `activate_joint` after completion would scrap the workpiece, per the "single-use processing" rule.  

**Preserved Explanations**  
- The success here might depend on starting conditions (e.g., pre-calibrated fixtures, unmodified stock). Alternative paths remain plausible in different configurations.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: **Shape Joint Directly When Activated Joint Is Present**

**Supported Rules**  
- If the `output:activate_joint` is available in starting stock, the `shape_joint` tool suffices to produce the required `output:shape_joint` (observed in steps 2–4).  
- Inspection confirms available outputs and completed operations, enabling direct submission after shaping (step 3).  
- Submission via `finish_work_order` is valid when the target output (`output:shape_joint`) is present (step 4).  

**Applicability**  
- This rule applies when the starting stock includes `output:activate_joint` and no additional dependencies (e.g., calibration, core treatment) are required.  
- Independent operations (e.g., `calibrate_bench`, `treat_core`) are irrelevant here but may be necessary in other contexts.  

**Unresolved Cases**  
- **Untested Possibility**: Could `shape_joint` require prerequisites not mentioned here (e.g., `calibrate_bench`)?  
- **Evidence-Ruled-Out**: No need for `form_core`, `assemble_unit`, or `package_unit` in this case, as they are unrelated to the shaped joint target.  

**Alternatives Preserved**  
- A single example cannot confirm whether `shape_joint` always bypasses intermediate steps or if other configurations (e.g., missing `activate_joint`) require additional processing.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: **Form Core and Assemble Unit for Product-Luma Acceptance**

**Observations Establish:**  
- The presence of `output:treat_core` in starting stock (precondition).  
- Successful execution of `form_core` and `assemble_unit` (steps 1 and 3) enabled submission via `finish_work_order` (step 4).  
- Inspection (step 2) confirmed `form_core` completed successfully, with `output:form_core` and `output:treat_core` available.  
- Submission succeeded with `assemble_unit` and `form_core` outputs present, implying these are part of the acceptance rule for `product-luma`.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Whether `tune_unit` or `package_unit` are required for `product-luma` (not executed in this case).  
- **Ruled Out:** Repeating `form_core` or `assemble_unit` (single-use processing; repetition would scrap the workpiece).  

**Applicability and Alternatives:**  
- This sequence assumes `treat_core` is a given input and `form_core`/`assemble_unit` are required outputs for `product-luma`.  
- Alternative paths (e.g., using `package_unit` instead of `assemble_unit`) remain untested and depend on the hidden acceptance rules.  
- A single example cannot confirm universal requirements; further cases may reveal additional dependencies.  

**Preserved Explanations:**  
- The success here may hinge on `form_core` generating a required intermediate output, even though `treat_core` was already present.  
- The role of `inspect` (step 2) in validating prerequisites before proceeding to assembly is critical for avoiding irreversible failures.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Product-Vela Assembly Workflow

**Established Rules from Observations:**  
- When the `activated_joint` is already present in starting stock, completing `shape_joint` and `calibrate_bench` suffices for product-vela acceptance via `finish_work_order`.  
- The submission succeeded without requiring `form_core`, `treat_core`, or other tool outputs, indicating these are not mandatory for this specific product-vela instance.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether other toolchains (e.g., `form_core` → `treat_core` → `assemble_unit`) could also satisfy product-vela requirements under different starting conditions.  
- **Ruled Out:** The need for `assemble_unit`, `package_unit`, or `tune_unit` in this specific case, as their omission did not prevent successful submission.  

**Constraints & Alternatives:**  
- The `activated_joint` prerequisite must be present (as per starting_stock).  
- The order of `shape_joint` → `calibrate_bench` → `finish_work_order` worked here, but independent operations (e.g., reordering steps) may be valid if untested.  
- A single example cannot confirm universality; other trajectories may require additional steps or different outputs.  

**Preserved Explanations:**  
- The acceptance rule for product-vela likely includes `activated_joint`, `output:shape_joint`, and `output:calibrate_bench` based on this case.  
- No evidence confirms or denies dependencies on unexecuted tools (e.g., `form_core`).
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Tuning-Station Output Production

**Established Rules:**  
- To produce `output:tune_unit`, the sequence **`activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit`** must be completed in order, given the starting stock includes `output:form_core`, `output:assemble_unit`, and `output:treat_core`.  
- The `inspect` tool is not explicitly required here, as the trajectory succeeded without it, but it could be used to confirm prerequisites.  
- Submission via `finish_work_order` is valid when the target output (`output:tune_unit`) is available.  

**Untested Possibilities:**  
- Could `calibrate_bench` be omitted if the fixture was already calibrated? (Not ruled out by this trajectory.)  
- Could `tune_unit` bypass prior joint operations if alternative inputs were available? (Unconfirmed; this trajectory required all steps.)  

**Evidence-Ruled-Out Cases:**  
- Repeating a completed operation (e.g., re-running `activate_joint`) would scrap the workpiece, as per the rules.  
- Submitting before `output:tune_unit` is available (e.g., at step 3) would fail, as the terminal success only occurred after all steps.  

**Alternative Explanations Preserved:**  
- The order of independent operations (e.g., `package_unit`, `deliver`) might vary if required by different acceptance rules.  
- Other paths to `output:tune_unit` might exist if starting stock or prerequisites differ.  

This skill reflects the observed dependencies but avoids overgeneralizing beyond this instance.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Product Delivery Workflow

**Established Rules from Observations:**  
- To deliver a product, the sequence `activate_joint → shape_joint → calibrate_bench → tune_unit → package_unit` must be completed, followed by `deliver`.  
- The starting stock included pre-existing outputs (`treated_core`, `formed_core`, `assemble_unit`), but the trajectory explicitly executed the above steps regardless, suggesting these operations are required for delivery even with partial pre-existing outputs.  
- The `deliver` action succeeded only after all intermediate processing steps were completed, implying the acceptance rule for delivery depends on these outputs being present.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether steps like `calibrate_bench` or `tune_unit` could be skipped if their outputs are already present in the starting stock (not observed here).  
- **Ruled Out:** Repeating steps (e.g., re-running `activate_joint`) or submitting before completing the full sequence (`deliver` without prior packaging/tuning) would scrap the workpiece (per instructions, but not directly tested here).  

**Notes on Alternatives:**  
- The order of independent operations (e.g., `calibrate_bench` vs. `tune_unit`) may be flexible if rules allow, but this trajectory executed them sequentially.  
- The `inspect` tool was not used, but its role in confirming outputs is implied by the successful `deliver` outcome.  

**Preserved Scope:**  
- Focus on completing the required processing chain for delivery, reusing pre-existing outputs where applicable.  
- Avoid assumptions about dependencies not explicitly enforced by the acceptance rules.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Product Assembly and Delivery Workflow**

**Supported Rules:**  
- To deliver a qualified product, the sequence **form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit** must be completed, followed by `deliver`.  
- The starting stock includes **activated joint** and **treated core**, but **form_core** is explicitly required to generate the formed core output, indicating it is a prerequisite for downstream assembly.  
- Independent operations (e.g., `calibrate_bench`) may be reordered relative to others, but **all six processing steps** (form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) are necessary for delivery acceptance.  

**Applicability:**  
- This workflow applies when the target is **"Produce and deliver one qualified product"** and the submission tool is `deliver`.  
- The **treated core** and **activated joint** in starting_stock are preconditions but do not replace the need for **form_core** (which generates a distinct output).  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative sequences (e.g., reordering `calibrate_bench` or `tune_unit`) or substituting steps (e.g., using `finish_work_order` instead of `deliver`) are unconfirmed.  
- **Ruled Out:** Skipping any of the six processing steps (e.g., omitting `package_unit`) would fail delivery acceptance, as evidenced by the trajectory’s successful completion only after all were executed.  

**Observations:**  
- The trajectory confirms that **all six steps** are required for delivery, but does not establish whether they are strictly ordered or if parallel/alternative paths exist.  
- The `inspect` tool’s ability to infer prior processing from `starting_stock` and `episode_completed_operations` ensures compliance with fixed acceptance rules.  

**Preserved Alternatives:**  
- The exact order of independent steps (e.g., `calibrate_bench` vs. `tune_unit`) may vary, provided dependencies (e.g., `assemble_unit` requiring prior shaping) are respected.  
- The role of `form_core` (distinct from `treat_core`) suggests separate acceptance criteria for core-forming and core-treatment outputs.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Product Delivery Workflow

**Supported Rules:**  
1. **Core Treatment and Formation:** The `treat_core` and `form_core` operations are required to prepare the core component. This is inferred from the sequence of steps where `treat_core` (step 1) preceded `form_core` (step 2), and both were prerequisites for downstream operations.  
2. **Fixture Calibration:** `calibrate_bench` (step 3) must occur before assembly, as it was executed prior to `assemble_unit` (step 4).  
3. **Unit Assembly and Tuning:** `assemble_unit` (step 4) and `tune_unit` (step 5) are independent but sequential steps required to prepare the unit for packaging.  
4. **Packaging and Delivery:** `package_unit` (step 6) is a mandatory final step before delivery, as it produced the output required for `deliver` (step 7).  

**Applicability:**  
- The observed workflow assumes the starting stock included `output:shape_joint` and `output:activate_joint`, which were not modified during the episode.  
- All operations were performed in the order observed, with no evidence of reordering or redundancy.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative sequences (e.g., reordering `tune_unit` and `package_unit`) or skipping steps (e.g., if `calibrate_bench` is not strictly required) are not ruled out by this single example.  
- **Evidence-Ruled-Out Cases:** Repeating a completed operation (e.g., re-running `treat_core`) is explicitly prohibited by the rules and would scrap the workpiece, but this was not tested here.  

**Observations:**  
- The successful delivery required all outputs from `treat_core`, `form_core`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit`.  
- The `deliver` tool was used correctly after all prerequisites were met, confirming the acceptance rule for delivery.  

**Note:** This skill is provisional and derived from one successful episode. Further testing is needed to confirm if these steps are universally required or if alternative paths exist.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Core Formation Prerequisites

**Observed Rule**:  
To produce the `output:form_core`, the `treat_core` operation must be completed before attempting `form_core`. This is inferred from the failure of `form_core` in the trajectory, which occurred despite completing `shape_joint` and `calibrate_bench`. The terminal error "missing_processing_prerequisite" indicates that `treat_core` (or another untested dependency) was not executed prior to `form_core`.

**Applicability**:  
This rule applies to work orders targeting `output:form_core` when the starting stock includes `output:activate_joint` but not `output:treat_core`. The trajectory confirms that `treat_core` was not performed, and its absence likely caused the failure.

**Unresolved Cases**:  
- It is unclear whether `treat_core` is universally required for `form_core` or if alternative dependencies (e.g., `assemble_unit`, `tune_unit`) could suffice.  
- The trajectory does not confirm whether `treat_core` alone would resolve the prerequisite issue, as it was never tested.  

**Preserved Alternatives**:  
Other dependencies (e.g., `calibrate_bench`, `shape_joint`) may still be valid prerequisites in different configurations, but the evidence here rules out their sufficiency without `treat_core`.  

**Action Guidance**:  
For future tasks targeting `output:form_core`, prioritize completing `treat_core` before `form_core`, while verifying if other dependencies (e.g., `calibrate_bench`) remain valid.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Shaped Joint Production Workflow

**Established Rules from Observations:**
- The `shape_joint` operation **requires unmet prerequisites** when executed after `form_core`, `inspect`, and `assemble_unit` (as seen in step 4 of trajectory R12).  
- The `form_core` and `assemble_unit` steps **do not inherently satisfy** the input requirements for `shape_joint`.  
- The `treat_core` output is **pre-existing in starting_stock**, but it was not used as an input in the failed attempt.  

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled out**: The `shape_joint` operation cannot be completed without addressing its missing prerequisites (e.g., missing inputs like `activate_joint` or `calibrate_bench`).  
- **Untested**: Whether `activate_joint` (which produces `output:activate_joint`) or `calibrate_bench` (which produces `output:calibrate_bench`) could fulfill the prerequisite for `shape_joint` if executed before step 4.  

**Alternative Explanations Preserved:**
- The failure may stem from an untested dependency on `output:activate_joint` (not yet produced in the trajectory).  
- The `assemble_unit` output might require further processing (e.g., `tune_unit` or `package_unit`) before enabling `shape_joint`, but this is not confirmed by the evidence.  

**Actionable Insight:**  
To satisfy `shape_joint` prerequisites, test whether `activate_joint` or `calibrate_bench` must be executed prior to shaping the joint, based on the tool dependencies not explicitly stated in the provided rules.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Assemble-Unit Prerequisite Dependency

**Observed Conditions:**  
The attempt to execute `assemble_unit` failed with an irreversible "missing_processing_prerequisite" error, despite prior completion of `activate_joint`, `shape_joint`, `calibrate_bench`, and `treat_core`. The workpiece was scrapped, and the episode ended prematurely.  

**Supported Rules:**  
- The `assemble_unit` operation requires unmet prerequisites not satisfied by the available outputs (`output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:treat_core`).  
- Independent operations like `treat_core` may have succeeded without dependencies, but `assemble_unit` depends on untested prerequisites (e.g., `form_core`, `tune_unit`, or other unobserved inputs).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** The `assemble_unit` might require `form_core` (core-forming) or `tune_unit` (tuning station output), which were not executed in this trajectory.  
- **Ruled Out:** The failure was not caused by overuse of work units or repeated operations (resources were sufficient, and no prior steps were repeated).  

**Alternative Explanations Preserved:**  
- The `assemble_unit` might require a specific combination of outputs (e.g., `form_core` + `treat_core` + `calibrate_bench`) not explicitly tested here.  
- The `treat_core` step may have implicitly required `form_core`, but its success suggests this dependency was not enforced in this instance.  

**Actionable Insight:**  
To fulfill the `assemble_unit` target, ensure prerequisites like `form_core` or `tune_unit` are completed before attempting assembly, based on the observed failure mode.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Calibrate Fixture Prerequisites

**Observed Rule:**  
To produce the calibrated fixture output (`output:calibrate_bench`), the `calibrate_bench` operation must be executed **before** other dependent steps (e.g., `assemble_unit`, `activate_joint`) that require its output. The trajectory shows that attempting `calibrate_bench` after unrelated processing (`treat_core`, `form_core`, etc.) resulted in irreversible failure due to a missing prerequisite.

**Applicability:**  
- The required output `output:calibrate_bench` is explicitly named in the work order.  
- The failure at step 5 confirms that `calibrate_bench` cannot be executed without prior calibration dependencies (unspecified in the tool description but implied by the terminal error).  
- The starting stock had no prior processing, so `calibrate_bench` must be the first operation to establish the fixture baseline.

**Unresolved Cases:**  
- The exact prerequisites for `calibrate_bench` are not documented in the tool definitions.  
- Alternative explanations (e.g., `calibrate_bench` requiring `output:shape_joint` or `output:treat_core`) remain untested in this instance.  

**Actionable Insight:**  
Prioritize `calibrate_bench` as the first operation in future tasks to avoid irreversible failure. Reuse its output for subsequent steps, and inspect available resources before proceeding.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill:  
**Tuning-station output requires prerequisite processing steps beyond core treatment and joint activation.**  

#### Observations:  
- The trajectory completed `treat_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, and `form_core` successfully, producing their outputs.  
- The final attempt to run `tune_unit` failed due to a **missing processing prerequisite**, indicating that `tune_unit` requires an unmet dependency (e.g., an output not generated in the sequence).  

#### Applicability:  
- The evidence confirms that **core treatment, joint activation, and calibration** are insufficient for `tune_unit`.  
- The failure suggests that **additional steps** (e.g., `assemble_unit`, `package_unit`, or another untested operation) may be required as prerequisites for `tune_unit`.  

#### Unresolved Cases:  
- **Untested possibility**: `assemble_unit` or `package_unit` might be required for `tune_unit` (not used in this trajectory).  
- **Evidence rules out**: The sequence of core treatment, joint shaping, and calibration alone is incomplete for `tune_unit`.  

#### Notes:  
- A single trajectory cannot confirm or refute whether `assemble_unit` is universally required for `tune_unit`.  
- Alternative explanations (e.g., missing calibration steps, incorrect order of operations) remain plausible without explicit dependency rules.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Tuning-Station Output Production

**Established Conditions:**  
The trajectory shows that attempting to produce `output:tune_unit` failed due to a "missing_processing_prerequisite" when the available outputs included:  
- `output:form_core` (core-forming completed)  
- `output:assemble_unit` (assembly completed)  
- `output:shape_joint` (joint-shaping completed)  
- `output:activate_joint` (pre-existing in starting stock)  
- `output:treat_core` (pre-existing in starting stock).  

This confirms that the observed set of outputs **does not satisfy** the prerequisite(s) required to execute `tune_unit`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The combination of `form_core`, `assemble_unit`, `shape_joint`, `activate_joint`, and `treat_core` is insufficient to trigger `tune_unit`.  
- **Untested:** Whether additional steps (e.g., `calibrate_bench`, `package_unit`, or reordering operations) might resolve the missing prerequisite.  

**Alternative Explanations Preserved:**  
The failure could stem from:  
1. A dependency on an unexecuted tool (e.g., `calibrate_bench` or `package_unit`).  
2. A required sequence of operations (e.g., `tune_unit` needing to follow `assemble_unit` and `shape_joint` in a specific order).  
3. The pre-existing `treat_core` and `activate_joint` being invalid or incompatible with downstream steps.  

**Note:** A single example cannot establish universal rules (e.g., "always require `calibrate_bench`"). Further evidence is needed to confirm dependencies.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Packaging-Station Output Dependency

**Supported Rules:**
- To produce `output:package_unit`, prerequisites likely include completing `assemble_unit` and `tune_unit`.  
- The trajectory shows `assemble_unit` was completed (Step 4), but `tune_unit` was never executed, leading to a failure when attempting `package_unit` (Step 5).  
- The error `missing_processing_prerequisite` confirms a missing dependency for `package_unit`, though the exact required inputs are not explicitly documented in the tool definitions.  

**Applicability:**
- This skill applies to work orders targeting `output:package_unit` when `tune_unit` is not explicitly listed in starting_stock.  
- Reuse of `assemble_unit` output is valid, but `tune_unit` must be executed prior to packaging.  

**Unresolved Cases:**
- The exact input requirements for `package_unit` are not specified in the tool definitions, so alternative dependencies (e.g., `calibrate_bench`) cannot be ruled out.  
- A single example cannot confirm whether `tune_unit` is universally required for `package_unit`.  

**Observations:**
- Steps 1–4 (activating joint, shaping joint, calibrating bench, assembling unit) were valid but insufficient for packaging.  
- The failure at Step 5 establishes that `package_unit` cannot be completed without addressing untested prerequisites like `tune_unit`.  

**Preserved Alternatives:**
- If `tune_unit` is not required, other missing steps (e.g., `form_core`, `treat_core`) might be responsible, though these were already present in starting_stock.  
- Reordering independent operations (e.g., `calibrate_bench` after `assemble_unit`) may not affect the critical dependency chain.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Product-Luma Assembly Workflow

**Supported Rules:**
- **Required Outputs for Product-Luma:** The qualified product-luma requires at least `output:form_core`, `output:assemble_unit`, and `output:package_unit` to satisfy acceptance rules. This is inferred from the failed submission after completing `treat_core`, `shape_joint`, `calibrate_bench`, and `form_core` (but not `assemble_unit` or `package_unit`).
- **Processing Dependencies:** `form_core` must precede `assemble_unit` and `package_unit`, as core formation is a prerequisite for assembly and packaging. The trajectory shows `form_core` was completed before the failed submission, aligning with this dependency.

**Applicability:**
- If the workpiece lacks `assemble_unit` or `package_unit` at submission, the product-luma target will be rejected. The evidence confirms this: the submission after step 4 (missing these outputs) was rejected, while `form_core` alone was insufficient.

**Unresolved Cases:**
- **Untested Possibility:** Whether `output:tune_unit` or `output:calibrate_bench` are also required for product-luma acceptance. The trajectory includes `calibrate_bench` but does not confirm its necessity, as the failure occurred after incomplete assembly/packaging.
- **Alternative Explanations:** The rejection could theoretically stem from missing `output:treat_core` or `output:shape_joint` if they were required, but the trajectory shows both were present at submission. Thus, these are ruled out by the evidence.

**Actionable Insight:**  
To qualify product-luma, ensure `assemble_unit` and `package_unit` are completed after `form_core`. Reordering independent operations (e.g., `calibrate_bench`) is permissible but does not substitute for missing required outputs.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Product-Vela Assembly Workflow

**Observed Rules & Dependencies**  
- **Required Outputs**: The `product-vela` target necessitates at least `output:form_core`, `output:treat_core`, `output:activate_joint`, `output:assemble_unit`, and `output:shape_joint` (all present in the failed attempt).  
- **Submission Failure**: Despite completing these steps, `finish_work_order` was rejected, indicating additional unmet requirements.  
- **Starting Stock**: The `treat_core` output was pre-existing, but `form_core` was redundantly executed (possibly unnecessary, but not disallowed).  

**Evidence-Ruled-Out Possibilities**  
- **Incomplete Acceptance Rule**: The trajectory confirms that the 5 steps executed (form_core → activate_joint → assemble_unit → shape_joint → finish_work_order) are insufficient for `product-vela` acceptance.  

**Untested Possibilities**  
- **Missing Final Steps**: The acceptance rule likely requires additional outputs (e.g., `output:package_unit` or `output:tune_unit`) or a `deliver` submission, which were not tested.  
- **Order Dependency**: The `assemble_unit` may require prior calibration (`calibrate_bench`) or tuning (`tune_unit`), though this is not explicitly enforced by the observed steps.  

**Alternative Explanations**  
- The `treat_core` pre-stock might have been invalid, necessitating a `form_core` → `treat_core` chain.  
- The `finish_work_order` tool may require explicit confirmation of all acceptance-rule outputs via `inspect` before submission.  

**Preserved Scope**  
- Avoid repeating `form_core` unless `treat_core` is invalidated.  
- Test if `package_unit` or `tune_unit` completes the acceptance rule.  
- Validate whether `deliver` (vs. `finish_work_order`) is the correct submission tool for `product-vela`.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Packaging as a Delivery Prerequisite

**Observed Conditions:**  
The trajectory shows that completing `form_core`, `assemble_unit`, `calibrate_bench`, and `tune_unit` did not suffice for delivery. The `deliver` action failed despite producing outputs including `output:tune_unit` and others. The terminal cause was `publication_rejected`, indicating incomplete product acceptance rules.

**Established Rule:**  
Delivery requires all outputs in the product’s acceptance rule. The trajectory confirms that **`package_unit`** (producing `output:package_unit`) was **not executed** before delivery, which likely violates the acceptance rule for the product. The evidence **rules out** delivery without packaging in this case.

**Untested Possibility:**  
Alternative acceptance rules (e.g., skipping packaging if `tune_unit` alone suffices) are not confirmed here. The failure could also stem from missing prerequisites for `assemble_unit` or `calibrate_bench`, but the starting_stock already included `output:activate_joint`, `output:shape_joint`, and `output:treat_core`, which may have fulfilled those dependencies.

**Actionable Insight:**  
To qualify for delivery, **`package_unit` must be executed** after tuning. This step was omitted in the trajectory, leading to rejection. Future tasks should prioritize packaging as a terminal prerequisite unless explicitly waived by the acceptance rules.
</trajectory_skill>