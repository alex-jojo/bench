<trajectory_skill id="R01">


### Provisional Skill: Treated Core Production

**Supported Rule:**  
The `treat_core` operation is required to generate the `output:treat_core` when it is the sole target of the work order. This is confirmed by the trajectory where `treat_core` was executed once, producing the required output, followed by successful submission via `finish_work_order`.

**Applicability:**  
- **Inputs:** No prerequisites are required for `treat_core` in this case (starting_stock was empty, and no prior operations were needed).  
- **Output:** Directly satisfies the target `output:treat_core` without requiring additional processing steps.  
- **Submission:** `finish_work_order` is used to submit the completed output, as specified in the work order.

**Unresolved Cases:**  
- **Untested Possibility:** Whether `treat_core` depends on prior operations (e.g., `form_core` or `calibrate_bench`) in other scenarios. The evidence here does not rule out such dependencies.  
- **Alternative Explanations:** The trajectory does not confirm if `treat_core` could fail or require adjustments (e.g., calibration). The success here may not generalize to cases with defective starting materials or environmental constraints.  

**Observations:**  
- The trajectory shows `treat_core` as a standalone operation that completes the target.  
- No other operations (e.g., `inspect`, `assemble_unit`) were needed for this specific goal.  
- The evidence rules out the need for intermediate steps like `form_core` in this instance.  

**Preserved Alternatives:**  
Other workflows (e.g., involving `form_core` → `treat_core`) may be valid for different starting conditions or acceptance rules. This skill applies only to cases where `output:treat_core` is the direct target with no prior processing requirements.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core Output Directly  
**Supported Rule:**  
When the target is to produce `output:form_core` and the starting stock includes `output:treat_core` (but not `output:form_core`), executing `form_core` directly achieves the goal without requiring prior steps.  

**Applicability:**  
- The trajectory confirms that `form_core` can be run immediately after inspection, producing the required output.  
- The presence of `output:treat_core` in starting stock does not block or require interaction with `form_core` in this case.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `form_core` might require additional prerequisites (e.g., `output:treat_core` as input) in other scenarios.  
- **Ruled Out:** The need to calibrate fixtures (`calibrate_bench`) or assemble units (`assemble_unit`) to achieve `output:form_core` in this specific case.  

**Alternative Explanations Preserved:**  
- The lack of explicit input requirements for `form_core` in the tool definition leaves open whether other dependencies might exist in different configurations.  
- The success here does not confirm `form_core` is universally independent of other steps.  

**Observation Context:**  
- `form_core` was executed successfully after initial inspection, with no prior processing steps.  
- Submission via `finish_work_order` was valid once `output:form_core` was available.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Activate Joint for Target Output

**Supported Rule**:  
To produce the `output:activate_joint` target, directly executing the `activate_joint` tool suffices when no prior processing is required. This was confirmed in this case by:  
- Initial inspection showing no available outputs (`available_outputs: []`).  
- Direct execution of `activate_joint` producing the required output (`available_outputs: ["output:activate_joint"]`).  
- Successful submission via `finish_work_order` after confirmation.  

**Applicability**:  
This rule applies when the workpiece starts with no prior processing (as per `starting_stock: No listed processing operation has been performed`) and the target is solely `output:activate_joint`.  

**Unresolved Cases**:  
- Whether other steps (e.g., `calibrate_bench`, `shape_joint`) are prerequisites in other scenarios (not tested here).  
- Whether intermediate inspections are necessary for correctness (this case used 2 inspections, but minimal steps could omit them).  

**Evidence**:  
- The trajectory confirms `activate_joint` alone completes the target.  
- No evidence rules out dependencies on other steps, but none were required here.  

**Alternative Explanations**:  
- If `calibrate_bench` or `shape_joint` were prerequisites for `activate_joint` in other contexts, this case would not have succeeded. However, such dependencies were not triggered here.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Shape Joint Output Production

**Supported Rules:**
- The `shape_joint` tool produces the required `output:shape_joint` when executed, provided the prerequisite `output:activate_joint` is already present in the starting stock (as confirmed by the initial inspection).
- Submission via `finish_work_order` succeeds immediately after producing the required output, without needing additional processing steps.

**Applicability:**
- This sequence applies when the target is `output:shape_joint` and the starting stock includes `output:activate_joint`. No other tools (e.g., `calibrate_bench`, `treat_core`) are required for this specific goal.

**Unresolved Cases:**
- The evidence does not test whether other operations (e.g., `inspect` after `shape_joint`) are strictly necessary or if `finish_work_order` could be called directly after `shape_joint` without the second inspection. 
- Alternative paths involving redundant steps (e.g., reusing `inspect` for validation) remain plausible but untested in this case.

**Observations:**
- The trajectory confirms that `shape_joint` completes successfully with one work unit spent and that submission is valid once the target output is available. 
- No conflicts or failures were observed in this specific execution.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production

**Established Rules from Observations:**  
- To produce `output:assemble_unit` (assembly-station output) when starting with no prior processing, the sequence `treat_core → form_core → activate_joint → shape_joint → assemble_unit` was required in this instance.  
- Submission via `finish_work_order` is valid for local orders targeting a named output (e.g., `output:assemble_unit`).  

**Applicability:**  
- This sequence applies when starting from unprocessed stock (`starting_stock` lists no prior outputs) and targeting `output:assemble_unit`.  
- Intermediate outputs (`output:treat_core`, `output:form_core`, etc.) are prerequisites for `assemble_unit` in this case.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative sequences (e.g., reordering `treat_core` and `form_core`, or skipping steps) may work but were not evaluated here.  
- **Evidence-Ruled-Out Cases:** No evidence suggests that `assemble_unit` can be produced without prior processing steps in this configuration.  

**Preserved Alternatives:**  
- The dependency chain observed here may not be universal; other trajectories could reveal different required steps or dependencies.  
- The use of `finish_work_order` assumes the target is a local order; `deliver` may be required for product/delivery orders (untested here).  

**Observation Context:**  
- This sequence consumed 5 work units and 6 calls, achieving optimal efficiency for this task.  
- Repeating or reordering steps (e.g., reusing `output:treat_core` after `form_core`) would risk scrapping the workpiece if prerequisites are missing.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Calibrate Fixture for Target Output

**Supported Rule**:  
To produce the *calibrated fixture output* (`output:calibrate_bench`), the **`calibrate_bench`** tool must be executed. This action is sufficient to meet the target when no other dependencies are explicitly required by the acceptance rule.

**Applicability**:  
- **Required Output**: `output:calibrate_bench` (target of the work order).  
- **Prerequisites**: None explicitly observed in this trajectory. The starting stock included unrelated outputs (`output:activate_joint`, `output:form_core`, `output:treat_core`), but they were not used in this instance.  

**Observations**:  
- The trajectory successfully completed the work order by directly invoking `calibrate_bench` after unrelated steps (`shape_joint`, `assemble_unit`).  
- The submission tool `finish_work_order` confirmed acceptance of the target output without requiring additional steps.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether other tools (e.g., `shape_joint`, `assemble_unit`) are required in different configurations or if dependencies exist for `calibrate_bench` (not observed here).  
- **Ruled Out**: The necessity of `shape_joint` or `assemble_unit` for this specific target, as their execution did not affect the acceptance of `output:calibrate_bench`.  

**Limitations**:  
- A single example cannot confirm whether `calibrate_bench` is universally independent of other steps. Alternative explanations (e.g., hidden dependencies) remain plausible but untested.  

**Preserved Explanations**:  
- The work order’s success may have relied on prior stock or unrelated processing, but this case does not confirm such dependencies.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Product-Nova Assembly Sequence**

**Established Rules from Observations:**  
- When the starting stock includes **activated joint**, **formed core**, and **treated core**, the successful production of **product-nova** requires completing the following processing steps:  
  1. **`shape_joint`** (to generate shaped joint output)  
  2. **`assemble_unit`** (to generate assembly-station output)  
  3. **`calibrate_bench`** (to generate calibrated fixture output)  
  4. **`tune_unit`** (to generate tuning-station output)  
- These steps, combined with the starting stock, satisfy the product-nova acceptance rule.  

**Applicability:**  
- The sequence assumes **independent operations** (as per public instructions) may be reordered, but all four steps are **required** in this instance.  
- The **`finish_work_order`** submission tool confirms completion when all outputs are present.  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Whether **`calibrate_bench`** or **`tune_unit`** are strictly necessary (e.g., could the product-nova accept outputs without them?).  
  - Whether alternative sequences (e.g., `tune_unit` before `assemble_unit`) would also succeed.  
- **Ruled Out by Evidence:**  
  - Repeating completed operations (e.g., re-running `shape_joint`) would scrap the workpiece, as observed in the "processing is single-use" rule.  
  - Submitting without all four steps (e.g., skipping `calibrate_bench`) would fail, as the terminal outcome only succeeded after all steps were completed.  

**Preserved Alternatives:**  
- The acceptance rule for product-nova may vary across instances (e.g., different required outputs).  
- Starting stock variations (e.g., missing `treated_core`) could alter required steps.  

This skill reflects the observed dependencies but avoids overgeneralizing beyond this single example.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Product Assembly and Delivery Workflow

**Supported Rules and Observations:**  
The trajectory establishes that to deliver a qualified product, the following sequence of processing steps is required:  
1. **Form Core** (`form_core`)  
2. **Assemble Unit** (`assemble_unit`)  
3. **Calibrate Bench** (`calibrate_bench`)  
4. **Tune Unit** (`tune_unit`)  
5. **Package Unit** (`package_unit`)  
6. **Deliver** (`deliver`)  

These steps were executed in order, with each producing a required output that contributed to the final deliverable. The inspection and submission succeeded only after all intermediate outputs were completed, confirming their necessity for this instance.  

**Applicability:**  
- The starting stock already included `treat_core`, `activate_joint`, and `shape_joint`, but the trajectory explicitly required additional processing (`form_core`, `assemble_unit`, etc.) to meet delivery criteria.  
- The `deliver` tool was used only after all intermediate outputs were confirmed via inspection.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative sequences (e.g., reordering `calibrate_bench` or `tune_unit`) or skipping steps (if prerequisites are met differently) are not ruled out by this single example.  
- **Evidence-Ruled-Out Cases:** Delivering without completing `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, or `package_unit` is invalid in this context, as the terminal success depended on their completion.  

**Constraints:**  
- Processing steps are single-use; repeating them would scrap the workpiece.  
- Work units and calls are finite, so efficiency depends on completing only required steps.  

This skill applies to tasks requiring a product delivery with similar dependencies, but further evidence is needed to generalize beyond this instance.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: **Product Delivery Workflow with Conditional Processing**

**Supported Rules:**  
- When starting stock includes `output:activate_joint` and `output:treat_core`, but lacks `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit`, these six steps must be completed in some order to satisfy delivery requirements.  
- The observed sequence (`form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit`) is one valid path, but the evidence does not confirm it is the only valid order. Independent operations (e.g., `calibrate_bench` and `tune_unit`) may be reordered if dependencies are met.  

**Applicability:**  
- This workflow applies to product delivery targets requiring all six outputs. Starting stock must be checked for pre-existing outputs to avoid redundant processing.  

**Unresolved Cases:**  
- Untested possibilities: Whether alternative sequences (e.g., `calibrate_bench` before `assemble_unit`) would also succeed.  
- Evidence rules out: Skipping any of the six steps (`form_core`, `shape_joint`, etc.) or delivering without them, as the terminal success only occurred after all were completed.  

**Observations from Trajectory R09:**  
- All six steps were executed in the observed order, with each producing required outputs.  
- `deliver` succeeded only after all six outputs were available, confirming their necessity.  
- Starting stock precluded reprocessing `activate_joint` and `treat_core`.  

**Preserved Alternatives:**  
- Reordering of independent steps (e.g., `calibrate_bench` and `tune_unit`) remains plausible.  
- No evidence confirms whether partial reordering (e.g., `tune_unit` before `assemble_unit`) would fail or succeed.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Assemble, Calibrate, Tune, Package, Deliver

**Observed Conditions & Supported Rules**  
The trajectory establishes that completing the sequence `assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` successfully fulfills a product-delivery target when:  
- Pre-existing outputs (`output:form_core`, `output:treat_core`, `output:shape_joint`, `output:activate_joint`) are available in starting_stock.  
- All steps are executed in order without repetition or missing prerequisites.  
- The `deliver` tool is used after packaging, confirming acceptance of the final product.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether steps like `calibrate_bench` or `tune_unit` are strictly required (e.g., could calibration be skipped if the bench was already calibrated?).  
- **Ruled Out**: Repeating a completed operation (e.g., re-assembling after `assemble_unit`) would scrap the workpiece, as observed in the "processing is single-use" rule.  

**Alternative Explanations Preserved**  
- The order of independent operations (e.g., `calibrate_bench` vs. `tune_unit`) might be reordered if dependencies allow.  
- Other pathways (e.g., skipping `calibrate_bench` if starting_stock included `output:calibrate_bench`) are not confirmed by this example.  

**Applicability**  
This sequence applies to delivery targets requiring all outputs in the acceptance rule, assuming starting_stock includes pre-formed core/joint components. Further testing is needed to confirm necessity of each step.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Calibration Prerequisite for Core Formation

**Observed Conditions:**  
- The `form_core` operation failed with a "missing_processing_prerequisite" error after `shape_joint` was completed.  
- The `calibrate_bench` operation was never executed in the trajectory.  
- The starting stock included `output:activate_joint` but no other processed outputs.  

**Established Rule:**  
The `form_core` tool requires the `calibrate_bench` output to be completed before it can succeed. This is inferred from the failure to produce `output:form_core` despite having `output:activate_joint` and `output:shape_joint` available.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The `form_core` operation cannot proceed without `calibrate_bench` (evidence from the terminal failure).  
- **Untested:** Whether other prerequisites (e.g., `treat_core`, `assemble_unit`) might also be required for `form_core` in different configurations.  

**Alternative Explanations Preserved:**  
- The failure could theoretically stem from unobserved dependencies (e.g., insufficient work units, incorrect ordering of `shape_joint` and `calibrate_bench`). However, the explicit error message directly links the failure to a missing prerequisite, prioritizing calibration as the critical missing step.  

**Applicability:**  
This rule applies to this instance but cannot be generalized as an "always" rule without further evidence. Future tasks requiring `form_core` should first verify `calibrate_bench` completion.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Shaped Joint Output Dependency

**Observed Conditions & Supported Rules**  
The trajectory establishes that attempting to execute `shape_joint` without prior completion of `activate_joint` resulted in irreversible failure (`candidate_void`). This implies a dependency: **`shape_joint` requires `activate_joint` as a prerequisite**. The workpiece was scrapped due to missing processing prerequisites, confirming that `activate_joint` was not performed before `shape_joint`.

**Untested Possibilities**  
- Alternative dependencies (e.g., `treat_core` or `form_core` as prerequisites for `shape_joint`) remain untested. The failure could also stem from missing inputs unrelated to `activate_joint`, though `treat_core` was present in starting_stock and `form_core` was completed.  
- The system’s fixed acceptance rules for `output:shape_joint` are not explicitly defined in the context, leaving room for other unobserved dependencies.

**Unresolved Cases**  
- The exact input requirements for `shape_joint` are not specified in the tool descriptions. While `activate_joint` is a plausible prerequisite based on failure, this cannot be confirmed as an absolute rule from a single example.  
- Reordering operations (e.g., `activate_joint` before `shape_joint`) might resolve the issue, but this remains unverified.  

**Actionable Insight**  
To produce `output:shape_joint`, ensure `activate_joint` is completed first. However, this is a provisional inference from this instance and requires validation in future tasks.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules and Observations:**
- **Prerequisite Dependency:** The `assemble_unit` tool requires all its inputs to be completed before execution. In this case, the failure at step 4 indicates that `assemble_unit` was attempted without meeting all prerequisites, likely including missing outputs like `output:form_core` (not observed in available_outputs at step 4).
- **Core-Processing Order:** The `treat_core` operation completed successfully (step 3), but this may have depended on prior `form_core` processing. However, `form_core` was never executed in this trajectory, suggesting it might be a required prerequisite for `treat_core` or `assemble_unit` (not explicitly confirmed here).
- **Starting Stock Context:** The `output:activate_joint` was pre-present, but other required components (e.g., `output:form_core`) were missing, leading to the irreversible failure when invoking `assemble_unit`.

**Applicability:**
- To produce `output:assemble_unit`, ensure all required inputs (e.g., `form_core`, `treat_core`, `shape_joint`, `activate_joint`) are completed in the correct order. The observed failure highlights that `form_core` may be a missing prerequisite in this case.

**Unresolved Cases:**
- **Untested Possibility:** Whether `calibrate_bench` or `tune_unit` are required for `assemble_unit` (no evidence for or against in this trajectory).
- **Alternative Explanations:** The failure could also stem from missing resources (e.g., `work_units` or `release_candidates`) or incorrect sequencing of independent operations (e.g., `shape_joint` and `treat_core`).

**Key Takeaway:**  
A single failed attempt (e.g., step 4) does not establish permanent rules. Always verify prerequisites via `inspect` before critical operations like `assemble_unit`, and ensure all required processing steps (e.g., `form_core`) are completed.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Assembly-Station Prerequisite Dependency

**Observed Rule**:  
The `assemble_unit` operation requires the `output:shape_joint` as a prerequisite, which was not present in the available outputs when the operation was attempted. The trajectory shows that the workpiece was scrapped (`candidate_void`) after attempting `assemble_unit` with only `output:activate_joint` and `output:treat_core` available, confirming that `output:shape_joint` is necessary for assembly.

**Applicability**:  
This rule applies to any task requiring `output:assemble_unit`, as the assembly station depends on the shaped joint (not the activated joint) being completed first. The evidence rules out `output:activate_joint` as a sufficient input for assembly in this context.

**Unresolved Cases**:  
- Whether `output:treat_core` or `output:form_core` alone could satisfy other assembly prerequisites (not tested here).  
- If alternative sequences (e.g., `shape_joint` → `activate_joint` → `assemble_unit`) might succeed, though the failure here suggests `output:shape_joint` is mandatory.  

**Preserved Explanations**:  
- The failure does not confirm that `output:form_core` is irrelevant to assembly.  
- The starting stock’s `output:treat_core` may still be valid for other operations not tested here.  

**Actionable Insight**:  
To produce `output:assemble_unit`, prioritize completing `shape_joint` before assembly. Reuse existing `output:treat_core` where applicable, but ensure `output:shape_joint` is present.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Calibrating the Fixture Output

**Observed Conditions & Supported Rules**  
- The `calibrate_bench` tool is required to produce the target output `output:calibrate_bench`.  
- In this instance, the attempt to execute `calibrate_bench` failed due to a **missing processing prerequisite**, as indicated by the terminal cause `"missing_processing_prerequisite"`.  
- Prior steps included `treat_core`, `activate_joint`, `shape_joint`, and `form_core`, but these did not satisfy the input requirements for `calibrate_bench`.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled Out**: The trajectory confirms that the sequence `treat_core → activate_joint → shape_joint → form_core → calibrate_bench` is insufficient to meet `calibrate_bench`'s prerequisites.  
- **Untested**: Alternative pathways (e.g., using `assemble_unit` or `package_unit` before `calibrate_bench`) or other input combinations for `calibrate_bench` are not evaluated here.  

**Unresolved Cases**  
- The exact prerequisites for `calibrate_bench` are not explicitly documented in the tool's description or the observed steps. This leaves ambiguity about which prior operations (if any) are required.  
- The starting_stock was empty, so no prior processing was available to fulfill `calibrate_bench`'s inputs.  

**Preserved Explanations**  
- A single example cannot establish that `calibrate_bench` **always** requires specific prior steps or that it **never** operates independently. Further evidence is needed to generalize.  
- The failure highlights the need to verify input dependencies for `calibrate_bench` before execution.  

**Actionable Insight**  
To achieve `output:calibrate_bench`, ensure all prerequisites for `calibrate_bench` are explicitly met, potentially involving untested operations or inputs not utilized in this trajectory.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Calibration Dependency for Tuning

**Supported Rules:**  
- To produce the tuning-station output (`output:tune_unit`), the **calibrated fixture** (`output:calibrate_bench`) must be present as a prerequisite.  
- The trajectory shows that attempting `tune_unit` without calibrating the bench results in irreversible failure (`missing_processing_prerequisite`).  

**Observations:**  
- The workpiece included `output:form_core`, `output:treat_core`, and intermediate steps like `activate_joint`, `shape_joint`, and `assemble_unit`, but the missing `output:calibrate_bench` caused the final `tune_unit` step to fail.  
- The system explicitly reports `missing_processing_prerequisite` when `tune_unit` was invoked, confirming the dependency.  

**Unresolved Cases:**  
- It is **untested** whether calibrating the bench (`calibrate_bench`) first would enable `tune_unit` to succeed, as this step was not attempted in the trajectory.  
- Alternative explanations (e.g., other untested prerequisites) remain possible but are not ruled out by the evidence.  

**Preserved Alternatives:**  
- The failure does not confirm that **only** `calibrate_bench` is required; other dependencies (e.g., packaging, joint activation) may also be involved.  
- The order of operations (e.g., calibrating before assembling) is not validated in this case.  

**Applicability:**  
This rule applies to tasks requiring `output:tune_unit` in this instance. A single example (this failure) does not establish an *always* or *never* rule.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Packaging-Station Output Dependency

**Established Rule:**  
To produce the `output:package_unit`, the `tune_unit` operation must be completed prior to packaging. This is inferred from the failure at step 5, where the `package_unit` attempt resulted in `missing_processing_prerequisite` despite completing `assemble_unit`, `shape_joint`, and `calibrate_bench`. The trajectory shows no execution of `tune_unit`, which may be a required input for packaging.

**Observations:**  
- The workpiece had `output:form_core` and `output:treat_core` preloaded but no `output:tune_unit`.  
- The `package_unit` tool was invoked without prior `tune_unit` completion, leading to irreversible failure.  
- The `tune_unit` operation was available in the toolset but never executed in this episode.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** `calibrate_bench` or `assemble_unit` alone are insufficient for packaging (as their completion did not prevent the later failure).  
- **Untested:** Whether `tune_unit` is the *only* prerequisite for `package_unit`, or if other steps (e.g., `activate_joint`) might also be required.  

**Alternative Explanations Preserved:**  
The dependency graph for `package_unit` is not fully observed. While `tune_unit` is a likely missing prerequisite, the system’s fixed acceptance rules could require additional steps not tested here. Future tasks should verify if `tune_unit` is part of the packaging-station’s input requirements.  

**Applicability:**  
This rule applies to work orders targeting `output:package_unit` when `tune_unit` is not already present in the starting stock.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Assemble Product-Nova Components with Required Packaging

**Established Rules from Observations:**
- To produce `product-nova`, the workpiece must include **`output:assemble_unit`**, **`output:calibrate_bench`**, and **`output:form_core`** (confirmed via successful processing steps and available outputs).
- **`output:treat_core`** and **`output:shape_joint`** are prerequisites for assembly (observed in steps 1–3, which were completed before `assemble_unit`).
- **`output:package_unit`** is **not confirmed** as completed in the trajectory (no step or observation includes it, and the submission failed despite 5/6 required outputs being marked as "new_required_outputs_completed").

**Untested Possibility vs. Ruled-Out Cases:**
- **Untested:** Whether `output:tune_unit` or `output:package_unit` is required for `product-nova` acceptance (the trajectory did not attempt either).
- **Ruled Out:** Repeating prior steps (e.g., re-running `form_core`) would scrap the workpiece (per public instructions, repeated operations end the order).

**Alternative Explanations Preserved:**
- The missing required output could be **`output:package_unit`** (most likely, given its absence in available_outputs at submission).
- The acceptance rule might instead require **`output:tune_unit`** (not tested in this trajectory).

**Actionable Insight:**
To meet `product-nova` acceptance, ensure **`package_unit`** (or another untested output) is completed before calling `finish_work_order`. Prior steps (treat_core → form_core → shape_joint → assemble_unit → calibrate_bench) are validated but insufficient without the final packaging or tuning step.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: **Ensure Completion of All Acceptance Rule Outputs Before Delivery**

#### Supported Rules:
- **Delivery prerequisites**: The `deliver` tool requires all outputs specified in the product's acceptance rule. The trajectory shows that the delivery attempt failed (`publication_rejected`), indicating at least one required output was missing or incomplete.
- **Observed steps**: The trajectory includes `treat_core`, `form_core`, `assemble_unit`, `calibrate_bench`, and `tune_unit`, but **`package_unit`** was never executed. This step is not explicitly ruled out by the evidence but is a plausible untested requirement for the acceptance rule.

#### Applicability:
- **Confirmed dependencies**: The starting stock included `output:activate_joint` and `output:shape_joint`, but the acceptance rule likely requires additional processed outputs (e.g., `output:package_unit`) not present in the final `available_outputs` list.
- **Unresolved cases**: The acceptance rule's exact composition is not disclosed. While `package_unit` is a candidate for omission, other untested steps (e.g., `inspect` to validate intermediate outputs) could also explain the failure.

#### Key Observations:
- The work order ended with 5 completed steps (`treat_core`, `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`) but failed delivery, suggesting incomplete fulfillment of the product's acceptance criteria.
- The `package_unit` tool was never invoked, leaving its necessity unverified. However, its absence aligns with the delivery rejection, as packaging is often a final prerequisite for product acceptance.

#### Alternative Explanations:
- The acceptance rule might require **inspection** of intermediate outputs (e.g., `inspect` to confirm `output:assemble_unit` meets quality standards).
- The `deliver` tool might have been used prematurely, before all required outputs (e.g., `output:package_unit`) were generated.

**Conclusion**: To avoid delivery rejection, ensure all outputs in the product's acceptance rule are explicitly completed and validated before invoking `deliver`. The trajectory highlights that `package_unit` is a likely untested requirement, but further evidence is needed to confirm this.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Direct Submission for Pre-existing Required Outputs**

**Supported Rules & Applicability**  
- If the `required_output` (e.g., `output:treat_core`) is explicitly stated to be present in `starting_stock`, **no processing is required**.  
- The `inspect` tool confirms available outputs, and submission via `finish_work_order` should be used immediately if the target is already present.  

**Observations from Trajectory R20**  
- The `starting_stock` explicitly states `output:treat_core` is present.  
- Attempting to process `form_core` and `treat_core` led to irreversible failure (`candidate_void`) and scrapping the workpiece.  
- The `inspect` step after `form_core` showed both `output:form_core` and `output:treat_core` as available, but processing `treat_core` was invalid.  

**Untested Possibility vs. Ruled-Out Cases**  
- **Ruled out**: Processing steps (e.g., `form_core`, `treat_core`) are unnecessary when the target output is already present.  
- **Untested**: Whether the pre-existing `output:treat_core` in `starting_stock` meets acceptance rules (e.g., validity, completeness).  

**Alternative Explanations Preserved**  
- The `starting_stock` might contain invalid or incomplete outputs (e.g., `output:treat_core` not meeting acceptance criteria). However, the evidence does not confirm this.  

**Actionable Insight**  
Prioritize `inspect` to verify pre-existing outputs, then use `finish_work_order` directly if the target is already available. Avoid redundant processing that triggers irreversible failure.
</trajectory_skill>