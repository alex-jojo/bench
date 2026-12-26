<trajectory_skill id="R01">


### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rule**:  
When the target is to produce `output:treat_core` and the starting stock contains no prior processing, the core-treatment station (`treat_core`) alone suffices to complete the work order. This is confirmed by the trajectory where `treat_core` was executed directly after initial inspection, producing the required output without intermediate steps.

**Applicability**:  
- **Inputs**: Unprocessed stock (as indicated by `starting_stock` stating "No listed processing operation has been performed").  
- **Operations**: `treat_core` is the only required processing step.  
- **Submission**: Use `finish_work_order` after confirming `output:treat_core` is available via inspection.  

**Unresolved Cases**:  
- **Untested Possibility**: Whether `treat_core` requires prior steps (e.g., `form_core`) in other contexts. The evidence here does not rule this out but also does not confirm it, as the starting stock was unprocessed.  
- **Alternative Explanation**: If the core-forming station (`form_core`) were a prerequisite in this instance, the trajectory would have included it. However, the successful outcome with only `treat_core` suggests it is not required here.  

**Observations**:  
- The trajectory confirms that `treat_core` produces the target output directly.  
- Reusing outputs or calibrating fixtures (`calibrate_bench`) was unnecessary in this case.  
- A single example cannot establish universal dependencies, so this rule applies to this specific configuration.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core Output Production

**Established Rules**  
- The `form_core` tool is required to produce the `output:form_core` target. Observations confirm that executing `form_core` successfully generates the required output (Step 2).  
- Inspection (`inspect`) is used to validate available outputs and confirm processing completion before submission (Steps 1 and 3).  
- The `finish_work_order` tool is used to submit the target once the required output is available (Step 4).  

**Applicability**  
- This sequence applies when the target is a single output (`output:form_core`) and the starting stock already includes prerequisites (e.g., `output:treat_core` was pre-present).  
- No other tools (e.g., `treat_core`, `calibrate_bench`) were required for this specific target, but their necessity in other contexts remains untested.  

**Unresolved Cases**  
- **Untested Possibility**: Whether `output:treat_core` is a prerequisite for `form_core` (though it was pre-present here, its role is unverified).  
- **Evidence-Ruled Out**: No need for assembly, packaging, or joint-related tools for this target.  

**Alternative Explanations**  
- The presence of `output:treat_core` in starting stock might be coincidental or unrelated to `form_core` execution.  
- Other workflows (e.g., involving `treat_core` as a dependent step) could exist but are not confirmed by this trajectory.  

**Preserved Dependencies**  
- `form_core` → `output:form_core` (directly observed).  
- `inspect` confirms post-processing state before submission.  

**Note**: This skill is specific to the `output:form_core` target and does not generalize to other product rules or dependencies not tested here.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Direct Activation for Joint Output

**Supported Rule:**  
To produce the `output:activate_joint` target, the `activate_joint` tool must be executed **without prior dependencies**. The trajectory confirms that no other processing steps (e.g., shaping, calibrating, or treating components) were required to achieve the target in this instance. The tool directly generates the required output when invoked.

**Applicability:**  
This rule applies when the target is explicitly `output:activate_joint` and the starting stock contains no pre-existing dependencies. The observed steps (inspect → activate_joint → inspect → submit) demonstrate that the tool can be used in isolation for this goal.

**Unresolved Cases:**  
- **Untested Possibility:** Could `activate_joint` require implicit prerequisites (e.g., a calibrated fixture or shaped joint) not observed here?  
- **Evidence-Ruled-Out Case:** The trajectory shows no need for `shape_joint`, `calibrate_bench`, or `treat_core` to complete this task. These steps were omitted and did not block success, suggesting they are not required for this specific target.

**Alternative Explanations Preserved:**  
While this example supports direct activation, other configurations might necessitate additional steps (e.g., if the joint required prior shaping). The evidence here does not confirm or refute such scenarios.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Shaping an Activated Joint Produces the Required Output

**Observed Conditions**:  
- The starting stock included the `output:activate_joint`.  
- Directly applying the `shape_joint` tool to this input produced the required `output:shape_joint`.  
- Inspection confirmed the shaped joint was available, and submission via `finish_work_order` succeeded.  

**Supported Rule**:  
If the `output:activate_joint` is present, applying the `shape_joint` tool satisfies the target for producing the shaped joint output.  

**Applicability**:  
This rule applies when the starting stock includes the activated joint and no additional prerequisites (e.g., calibration or core treatment) are required.  

**Unresolved Cases**:  
- **Untested Possibility**: Could other tools (e.g., `calibrate_bench`, `treat_core`) be prerequisites for shaping in other scenarios?  
- **Ruled Out**: The trajectory confirms that `shape_joint` alone sufficed here, but does not test whether intermediate steps (e.g., `tune_unit`) might be required in other configurations.  

**Alternative Explanations Preserved**:  
- The absence of `calibrate_bench` or `treat_core` in this case does not prove they are unnecessary in other contexts.  
- The success of `shape_joint` does not exclude the possibility of alternative pathways (e.g., assembling then shaping) if starting stock differed.  

This skill is provisional and scoped to the observed conditions of this instance.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules:**  
- To produce `output:assemble_unit`, the `form_core` operation must be completed first. This is evidenced by the trajectory where `form_core` was executed before `assemble_unit`, and `output:form_core` was available when `assemble_unit` was processed.  
- The `treat_core` output was already present in the starting stock, eliminating the need to process it explicitly.  

**Applicability:**  
- This rule applies when the target is `output:assemble_unit` and `treat_core` is pre-existing. The `form_core` step is mandatory to generate the required intermediate output for assembly.  

**Unresolved Cases:**  
- **Untested Possibilities:** Whether `calibrate_bench`, `shape_joint`, or other tools are prerequisites for `assemble_unit` in different configurations (not required here).  
- **Ruled Out:** `assemble_unit` cannot be completed without `form_core` in this instance, as attempting it without `form_core` would fail (per the irreversible failure rule).  

**Alternative Explanations Preserved:**  
- The trajectory does not confirm if `form_core` is universally required for `assemble_unit` across all scenarios (e.g., if `treat_core` were missing). This example only establishes a dependency under the given starting conditions.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Calibrate Fixture Output

**Established Rules**  
- The `calibrate_bench` tool **must be executed** to produce the required output `output:calibrate_bench`. This is confirmed by the trajectory, where the tool was called directly and succeeded in generating the target output.  

**Applicability**  
- This rule applies **universally** within this instance, as the calibration step is the only direct producer of the target output. No other tool in the provided list generates `output:calibrate_bench`.  

**Unresolved Cases**  
- **Untested Possibility**: Whether intermediate steps (e.g., `activate_joint`, `shape_joint`) are prerequisites for `calibrate_bench` or optional. The trajectory includes these steps, but this single example cannot confirm if they are required or merely coincidental.  
- **Evidence-Ruled-Out Possibility**: The output `output:calibrate_bench` **cannot** be achieved without invoking the `calibrate_bench` tool, as no other tool produces it.  

**Alternative Explanations**  
- The prior steps (`activate_joint`, `shape_joint`) may be part of a broader workflow or unrelated to the calibration task. Their inclusion in this trajectory does not prove dependency, as the instance’s starting stock was empty and no explicit rules link them to the target.  

**Preservation of Scope**  
- This skill focuses solely on the confirmed requirement of `calibrate_bench`. Independent operations (e.g., `tune_unit`, `form_core`) are not evaluated here, as they are unrelated to the target output.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: **Product-orion Assembly Workflow**

**Established Rules from Observations:**  
1. **Required Outputs for Product-orion:**  
   - `output:shape_joint` (joint-shaping station)  
   - `output:calibrate_bench` (fixture calibration)  
   - `output:tune_unit` (tuning station)  
   These three outputs were completed in sequence and submitted via `finish_work_order` to achieve successful product acceptance.  

2. **Submission Logic:**  
   - The `finish_work_order` tool is valid for product-orion targets when all required outputs are present.  
   - No intermediate inspection was needed; submission succeeded directly after completing the three steps.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:**  
  - Whether alternative sequences (e.g., `calibrate_bench` before `shape_joint`) or additional steps (e.g., `form_core`, `treat_core`) could also satisfy the product-orion acceptance rule.  
  - Whether partial reuse of starting_stock (e.g., skipping `shape_joint` if `output:activate_joint` sufficed) would work.  

- **Ruled Out:**  
  - Repeating a completed operation (e.g., re-running `shape_joint`) would not be valid, as it would scrap the workpiece (per common_instructions).  
  - Submitting before completing all three required outputs (`shape_joint`, `calibrate_bench`, `tune_unit`) is invalid, as the terminal outcome only succeeded after all were completed.  

**Preserved Alternatives:**  
- The acceptance rule for product-orion might require exactly these three outputs, but the instance does not confirm whether they are minimal or if other combinations (e.g., `assemble_unit` + `package_unit`) could also work.  
- The role of `output:activate_joint` in starting_stock remains untested as a potential substitute for `output:shape_joint`.  

**Applicability:**  
This skill applies to product-orion targets in this instance but cannot generalize to other product types or delivery orders without further evidence.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Product Delivery Workflow

**Supported Rules & Applicability**  
- **Required Outputs for Delivery**: The trajectory confirms that delivering a qualified product requires completing the following processing steps in any order (as independent operations are reorderable):  
  1. `shape_joint` (to generate `output:shape_joint`)  
  2. `assemble_unit` (to generate `output:assemble_unit`)  
  3. `calibrate_bench` (to generate `output:calibrate_bench`)  
  4. `tune_unit` (to generate `output:tune_unit`)  
  5. `package_unit` (to generate `output:package_unit`)  
  These outputs, combined with the pre-existing `output:treat_core` and `output:form_core` in starting_stock, satisfy the delivery acceptance rule.  

- **Submission Timing**: The `deliver` tool must be called **after** all required outputs are generated (as evidenced by the final step in the trajectory).  

**Unresolved Cases**  
- **Alternative Sequences**: The trajectory does not test whether subsets of these steps could be reordered or omitted (e.g., whether `calibrate_bench` is strictly required or if `tune_unit` could precede `package_unit`). The evidence only confirms that the specific sequence used was valid.  
- **Redundancy**: The pre-existing `output:treat_core` and `output:form_core` were not reprocessed, but it is unclear if reprocessing them would invalidate the delivery (no evidence rules this out).  

**Evidence-Ruled-Out Possibilities**  
- Missing any of the five dynamically generated outputs (`shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) **before** calling `deliver` would fail delivery (as the trajectory’s success depended on their completion).  
- Repeating a completed operation (e.g., re-running `shape_joint`) would scrap the workpiece, as per the "single-use processing" rule.  

**Preserved Explanations**  
- The delivery acceptance rule likely requires **all** outputs listed in the final `available_outputs` (excluding pre-existing ones) to be generated via processing.  
- The starting_stock’s `output:treat_core` and `output:form_core` were not regenerated, suggesting they are acceptable as-is for delivery.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Product Delivery Workflow

**Established Rules from Observations:**
- To deliver a qualified product, the workpiece must undergo **form_core**, **assemble_unit**, **shape_joint**, **calibrate_bench**, **tune_unit**, and **package_unit** in sequence (as observed in this trajectory). These steps generated the required outputs (`output:form_core`, `output:assemble_unit`, etc.) needed for delivery acceptance.
- Starting stock already included `output:activate_joint` and `output:treat_core`, so they were prerequisites for this workflow but not processed here.

**Untested Possibilities:**
- Alternative sequences of independent operations (e.g., reordering `calibrate_bench` or `tune_unit`) might still succeed if all required outputs are eventually produced, as the rules allow reordering of "independent legal operations."
- The necessity of all six steps (`form_core`, `assemble_unit`, etc.) for delivery is provisional; this instance does not rule out fewer steps under different starting conditions or acceptance rules.

**Unresolved Cases:**
- Whether partial outputs or alternative processing paths (e.g., skipping `package_unit` if delivery rules changed) could suffice for acceptance. This trajectory does not test such scenarios.

**Preserved Constraints:**
- Processing is irreversible; repeating a completed step scrapps the workpiece. Thus, the observed sequence reflects a minimal, valid path for this instance.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Product Delivery Workflow

**Established Rules from Observations**  
- **Required Processing Sequence**: To deliver a qualified product, the trajectory confirms the necessity of completing the following steps in a logically ordered workflow:  
  1. **treat_core** (core treatment)  
  2. **shape_joint** (joint shaping)  
  3. **calibrate_bench** (fixture calibration)  
  4. **tune_unit** (unit tuning)  
  5. **form_core** (core forming)  
  6. **assemble_unit** (assembly)  
  7. **package_unit** (packaging)  
  8. **deliver** (final submission).  

- **Initial Stock Dependency**: The activated joint (`output:activate_joint`) was pre-existing in the starting stock, eliminating the need for `activate_joint` processing.  

- **Resource Management**: The trajectory used 7 work units (out of 24 available) and 8 calls, achieving optimal efficiency.  

**Untested Possibilities**  
- **Reordering Independence**: While the observed sequence worked, the instructions allow reordering of "independent legal operations." Alternative valid sequences (e.g., `calibrate_bench` before `treat_core`) are not ruled out by this evidence.  
- **Optional Steps**: No evidence confirms whether steps like `tune_unit` or `calibrate_bench` are strictly required or if their omission could be compensated by other processes.  

**Unresolved Cases**  
- **Acceptance Rules**: The exact acceptance criteria for `deliver` (e.g., whether all listed outputs in the trajectory are mandatory) are not explicitly defined in the public context.  
- **Single-Example Limitation**: This trajectory cannot establish universal rules (e.g., "always perform `treat_core` first")—only that this sequence succeeded in this instance.  

**Preserved Explanations**  
- The success of this workflow depends on completing all steps leading to `deliver`, but alternative paths may exist. Further testing is required to validate dependencies or redundancies.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Core Formation Prerequisites

**Observed Conditions:**  
- The `form_core` operation failed with a `missing_processing_prerequisite` error after completing `shape_joint`, `calibrate_bench`, and `tune_unit`.  
- Available outputs at failure: `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`.  
- The required output `output:form_core` was never produced.  

**Established Rules:**  
- The sequence `shape_joint → calibrate_bench → tune_unit` is insufficient to satisfy `form_core`'s prerequisites.  
- The `form_core` tool requires at least one unmet input (not explicitly listed in available outputs).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The `form_core` prerequisite is not satisfied by `shape_joint`, `calibrate_bench`, or `tune_unit` alone.  
- **Untested:** Whether `treat_core` (unexecuted in this trajectory) or other untried operations (e.g., `assemble_unit`, `package_unit`) are required for `form_core`.  

**Alternative Explanations Preserved:**  
- The missing prerequisite could involve an untested tool (e.g., `treat_core`) or a dependency on a different order of operations.  
- The `form_core` input requirements may include a combination of untested prerequisites (e.g., `output:calibrate_bench` + `output:treat_core`).  

**Note:** A single failure does not confirm or refute the necessity of any specific tool. Reordering steps or adding untested operations (e.g., `treat_core`) remains viable for future attempts.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Activate Joint Before Shaping**

**Observations:**  
- The trajectory attempted to produce `output:shape_joint` after `form_core`, `inspect`, and `assemble_unit`, but it failed with a "missing_processing_prerequisite" error.  
- The `shape_joint` tool was executed without prior activation of the joint (`activate_joint`), which was not completed in this sequence.  

**Established Rule:**  
- **`activate_joint` must be completed before `shape_joint`** to satisfy prerequisites for shaping the joint. This is inferred from the failure to produce `output:shape_joint` without prior activation.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** `shape_joint` can be executed without `activate_joint` (evidence: failure in this case).  
- **Untested:** Whether other prerequisites (e.g., `calibrate_bench`, `treat_core`, or `assemble_unit`) are required for `shape_joint` (not confirmed here).  

**Alternative Explanations Preserved:**  
- The failure might also depend on untested dependencies (e.g., missing calibration or untreated core). This single example does not confirm or deny other potential prerequisites.  

**Applicability:**  
- For future tasks targeting `output:shape_joint`, ensure `activate_joint` is completed first. Reuse existing outputs like `treat_core` or `assemble_unit` if available, but prioritize prerequisite validation.  

**Note:** This skill is provisional and context-specific to this instance. Further testing is required to confirm if `activate_joint` is universally required for `shape_joint`.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules:**
- To produce `output:assemble_unit`, prerequisites likely include completing `form_core` and `treat_core` (as inferred from the failure to assemble_unit despite completing treat_core but missing form_core in available outputs).
- `assemble_unit` requires all outputs in its acceptance rule, which may include `form_core`, `treat_core`, and other untested dependencies.

**Applicability:**
- This rule applies when the workpiece lacks `form_core` (not present in starting_stock or generated in the trajectory) and attempts to assemble_unit fail due to missing prerequisites.
- Independent operations like `calibrate_bench`, `tune_unit`, and `shape_joint` can be performed in parallel but do not fulfill assembly-unit prerequisites.

**Unresolved Cases:**
- The exact acceptance rule for `assemble_unit` is not explicitly observed. While `treat_core` was completed, the missing `form_core` (not generated in the trajectory) likely caused the failure. Alternative explanations (e.g., missing `package_unit` or `activate_joint`) are ruled out by the observed starting_stock and available_outputs.
- A single example cannot confirm whether `form_core` is universally required for `assemble_unit` or if other configurations might bypass it.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Calibrating the Fixture  
**Observations:**  
- The trajectory attempted to produce `output:calibrate_bench` after completing `form_core`, `assemble_unit`, and `activate_joint`.  
- The `calibrate_bench` operation failed with a **missing processing prerequisite**, indicating a required input or prior step was unmet.  
- The workpiece was scrapped, and the task failed, despite the presence of `output:treat_core` (from starting stock) and intermediate outputs (`form_core`, `assemble_unit`, `activate_joint`).  

**Supported Rules:**  
- `calibrate_bench` requires **unobserved prerequisites** beyond the listed intermediate outputs. The failure suggests dependencies not fulfilled (e.g., a missing component, sequence, or input).  
- Reusing `output:treat_core` (starting stock) and completing `form_core`, `assemble_unit`, and `activate_joint` **did not suffice** to enable `calibrate_bench`.  

**Unresolved Cases:**  
- **Untested possibilities:**  
  - The missing prerequisite might involve a **tuning operation** (e.g., `tune_unit`) or a **packaging step** (e.g., `package_unit`) not executed in this trajectory.  
  - The order of operations (e.g., `assemble_unit` before `activate_joint`) might conflict with hidden dependencies.  
- **Evidence rules out:**  
  - Directly invoking `calibrate_bench` without addressing its unobserved prerequisites.  
  - Assuming `output:treat_core` alone satisfies all requirements for `calibrate_bench`.  

**Alternative Explanations:**  
- The `calibrate_bench` tool may require **all outputs from core-processing steps** (e.g., `form_core`, `treat_core`) and **assembly/joint steps** (e.g., `assemble_unit`, `activate_joint`) to be completed in a specific sequence.  
- The failure could stem from **insufficient work units** (20 remaining after 4 calls), but this is not explicitly tied to the prerequisite error.  

**Conclusion:**  
A single trajectory cannot confirm or refute the necessity of `tune_unit` or `package_unit` for `calibrate_bench`. Future attempts should test these dependencies while preserving the observed steps (`form_core`, `assemble_unit`, `activate_joint`) and ensuring all prerequisites are explicitly met.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Tuning-Station Output Production

**Observed Conditions:**  
- The work order target is to produce `output:tune_unit`.  
- Steps completed before the failure included:  
  - `treat_core` → `form_core` → `activate_joint` → `assemble_unit` → `shape_joint`.  
- The final attempt to run `tune_unit` resulted in a **missing_processing_prerequisite** error, scrapping the workpiece.  

**Supported Rules:**  
1. **Prerequisite Dependency:** The `tune_unit` tool requires at least one untested prerequisite not satisfied by the completed steps (e.g., `calibrate_bench`, `package_unit`, or a specific sequence of operations).  
2. **Acceptance Rule Scope:** The acceptance rule for `output:tune_unit` likely requires **more than the five outputs** completed before the failure (e.g., four required outputs, two of which were unmet).  

**Unresolved Cases:**  
- **Untested Possibility:** The missing prerequisite could involve an unused tool (e.g., `calibrate_bench`) or an untested order of operations (e.g., `assemble_unit` must precede `treat_core`).  
- **Evidence-Ruled-Out Possibility:** The steps `treat_core` → `form_core` → `activate_joint` → `assemble_unit` → `shape_joint` **alone** are insufficient for `tune_unit`, as they triggered a failure.  

**Alternative Explanations:**  
- The acceptance rule for `output:tune_unit` may require **all outputs** from `treat_core`, `form_core`, `assemble_unit`, `shape_joint`, and **another untested output** (e.g., `package_unit`).  
- The failure might stem from **omitting** a required step (e.g., `calibrate_bench`) or **incorrect sequencing** of operations (e.g., `shape_joint` must follow `assemble_unit`).  

**Actionable Insight:**  
To produce `output:tune_unit`, ensure all prerequisites (including untested tools like `calibrate_bench`) are completed, and verify the sequence aligns with the fixed acceptance rules.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Packaging-Station Output Dependency

**Observed Rule:**  
To produce the `output:package_unit`, the `output:assemble_unit` must be completed first. This is inferred from the failure of the `package_unit` step in the trajectory, which occurred despite having `output:form_core` and other intermediate outputs. The missing prerequisite was likely the assembly-station output, as the work order’s acceptance rules for a product require all outputs in its acceptance rule, and `assemble_unit` was not executed.

**Applicability:**  
This rule applies when the target is `output:package_unit` and the starting stock does not include `output:assemble_unit`. The trajectory confirms that omitting `assemble_unit` leads to a `missing_processing_prerequisite` error during packaging.

**Unresolved Cases:**  
- It is untested whether other outputs (e.g., `output:tune_unit` or `output:calibrate_bench`) are required for `package_unit` in addition to `assemble_unit`.  
- The exact acceptance rule for `output:package_unit` is not explicitly stated in the tool definitions, leaving room for alternative dependencies.  

**Evidence Summary:**  
- **Confirmed:** `package_unit` failed when `assemble_unit` was not completed.  
- **Ruled Out:** `package_unit` can be completed without `assemble_unit` (as this case shows).  
- **Untested:** Whether other dependencies (e.g., `output:treat_core` or `output:shape_joint`) are also required for `package_unit`.  

**Actionable Insight:**  
Future tasks targeting `output:package_unit` must prioritize completing `assemble_unit` before attempting packaging. Reuse of existing outputs (e.g., `output:treat_core`) should not substitute for required dependencies like `assemble_unit`.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Tune Unit Prerequisite for Packaging**

**Observations:**  
The trajectory shows that attempting `package_unit` failed with a `missing_processing_prerequisite` error after completing `assemble_unit`, `shape_joint`, and other steps. The available outputs at the time included `output:assemble_unit` but not `output:tune_unit`. The work order's target required `output:package_unit`, which likely depends on `tune_unit` (as it was listed in the tools but not executed). The evidence rules out completing `package_unit` without first completing `tune_unit`.

**Untested Possibility:**  
Other prerequisites (e.g., `treat_core` or `form_core`) might also be required for `package_unit`, but these were already present in the starting stock and not explicitly linked to the failure.  

**Applicability:**  
This rule applies to product orders requiring `output:package_unit` when `tune_unit` is not explicitly included in the starting stock. Independent operations like `calibrate_bench` or `shape_joint` can be reordered but do not substitute for missing prerequisites.  

**Unresolved Cases:**  
The exact acceptance rules for `package_unit` are not fully specified, so alternative dependencies (e.g., `treat_core` or `assemble_unit` alone) remain plausible but untested.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Product-orion Assembly Workflow

**Established Rules from Observations:**
- The **treated core** (already present in starting_stock) is a prerequisite for product-orion.
- The **form_core** step was executed redundantly, as the treated core was already available. This suggests the acceptance rule may not require re-forming a core that is already treated.
- **activate_joint → shape_joint → assemble_unit → calibrate_bench** forms a sequence of operations that were completed before submission. These steps produced intermediate outputs but did not satisfy the product-orion acceptance criteria.

**Unresolved Cases:**
- The **finish_work_order** submission failed with "publication_rejected," indicating missing required outputs or incomplete processing. The necessary acceptance rule for product-orion likely requires additional steps (e.g., `package_unit`, `tune_unit`, or other untested operations) beyond the ones executed.
- The **treat_core** step was not performed, but its output was already in starting_stock. This implies the acceptance rule may require the treated core as a base input, not its derivation.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled out**: Repeating `form_core` after a treated core is present is unnecessary and may violate dependencies (observed in step 1).
- **Untested**: Whether `package_unit` or `tune_unit` are required for product-orion acceptance (no evidence of these steps in the trajectory).

**Alternative Explanations:**
- The rejection might stem from missing a final assembly or packaging step (e.g., `package_unit`), which was not attempted.
- The `calibrate_bench` output may require integration with other components (e.g., `tune_unit`) to meet acceptance rules, but this remains unverified.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill:  
**Deliver requires all outputs in the acceptance rule, which includes `output:package_unit`.**  

#### Observations:  
- The trajectory completed `treat_core`, `form_core`, `calibrate_bench`, `tune_unit`, and `assemble_unit`, but **did not execute `package_unit`**.  
- The `deliver` action failed with `publication_rejected`, indicating the product did not meet acceptance criteria.  
- The `starting_stock` included `output:activate_joint` and `output:shape_joint`, but no evidence suggests these alone suffice for delivery.  

#### Applicability:  
- The failure to deliver implies **`output:package_unit`** (or another untested output) was likely missing from the final product.  
- The acceptance rule for delivery likely requires **all outputs** from relevant processing steps (e.g., `package_unit` after `assemble_unit`).  

#### Unresolved Cases:  
- **Untested possibility**: Could `assemble_unit` alone satisfy delivery requirements without `package_unit`? The evidence does not confirm this.  
- **Ruled out**: Delivering without completing `package_unit` (or equivalent) is invalid, as the attempt failed.  

#### Alternative Explanations:  
- The acceptance rule might require additional steps (e.g., `tune_unit` or `inspect`) not explicitly tested here.  
- The failure could stem from insufficient work units or incorrect ordering of steps, though the trajectory used 6/7 allowed calls.  

**Preserve:** The necessity of `package_unit` for delivery is inferred from the failure, but other dependencies remain unverified.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Direct Submission When Target Output Is Preloaded**

**Observations:**  
- The required output `output:treat_core` was explicitly stated to be present in the starting stock.  
- No prior processing steps (e.g., `form_core`, `treat_core`) were required to generate it.  
- The trajectory erroneously executed `form_core` (consuming 1 work unit) and attempted `treat_core` (which caused irreversible scrapping).  

**Supported Rule:**  
If the target output is already in the starting stock, **inspect** to confirm availability and use **finish_work_order** to submit immediately. No additional processing is needed.  

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Could the preloaded `output:treat_core` require validation via `inspect` before submission? (Not ruled out; inspection is still required to confirm availability.)  
- **Ruled Out:** Processing steps like `form_core` or `treat_core` are unnecessary and invalid when the target output is already present. Repeating such steps scrapps the workpiece.  

**Alternative Explanations Preserved:**  
- The initial stock’s `output:treat_core` might have been invalid, requiring reprocessing. However, this is not confirmed by the evidence.  
- The work order’s acceptance rules might implicitly require reprocessing even if the output is present, but this conflicts with the public task context’s emphasis on reusing existing outputs.  

**Actionable Guidance:**  
Prioritize inspecting preloaded outputs and submitting directly. Avoid redundant processing steps that consume resources and risk scrapping.
</trajectory_skill>