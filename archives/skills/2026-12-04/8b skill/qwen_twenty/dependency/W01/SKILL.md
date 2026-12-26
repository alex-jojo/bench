<trajectory_skill id="R01">


### Provisional Skill: Direct Processing for Single-Output Targets  
**Supported Rules**:  
- If a work order requires a single output (e.g., `output:treat_core`) with no listed prerequisites, directly process that output using its dedicated tool (`treat_core`).  
- Confirm completion via inspection (`inspect`) to verify the output is available before submission.  
- Use `finish_work_order` immediately after successful processing and inspection to finalize the task.  

**Applicability**:  
This rule applies to work orders where the target output is explicitly listed as the sole required deliverable (e.g., "Produce the treated core output"). It assumes no hidden dependencies or additional steps (e.g., calibration, assembly) are mandated by the instance’s fixed acceptance rules.  

**Unresolved Cases**:  
- **Multiple Outputs**: If the target requires multiple outputs (e.g., a product order with `form_core` and `assemble_unit`), this skill does not apply. Further steps would be needed to process all required outputs.  
- **Prerequisites**: If the target output depends on prior steps (e.g., `treat_core` requires `form_core`), this skill is invalid. The trajectory’s success here hinges on the absence of such dependencies.  
- **Alternative Paths**: While the evidence confirms `treat_core` suffices for this case, other workflows (e.g., calibrating the bench before treatment) remain untested and could be valid in different configurations.  

**Observations**:  
- The trajectory successfully achieved the goal in 2 processing steps (`treat_core` + `inspect`) and 1 submission step, aligning with the "minimum total calls" metric.  
- The `inspect` step after processing confirmed the output’s availability, adhering to the rule that submission requires all outputs in the acceptance rule.  
- The absence of prerequisite steps (e.g., `form_core`, `calibrate_bench`) in the starting stock and target definition rules out the need for additional processing.  

**Caveats**:  
This skill is **not generalizable** to all instances. A single successful case cannot establish an "always" rule. For example, if the target required `treat_core` **and** `package_unit`, this approach would fail. Always verify acceptance rules and starting stock before applying this strategy.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Formed Core Production via Treated Core Input  
**Supported Rules:**  
- **Direct Formation:** If the treated core (`output:treat_core`) is present in starting_stock, the `form_core` tool can be applied directly to produce the required `output:form_core` without intermediate steps.  
- **Submission Trigger:** Once `output:form_core` is available, the `finish_work_order` tool can be used to submit the deliverable, as the target output is met.  
- **Inspection Validation:** An intermediate inspection confirms the completion of `form_core` (via `episode_completed_operations`), ensuring no prior steps are missing.  

**Applicability:**  
This rule applies specifically to work orders where `output:treat_core` is pre-existing in starting_stock and the target is `output:form_core`.  

**Unresolved Cases:**  
- **Alternative Inputs:** If `output:treat_core` were not present, additional steps (e.g., `treat_core`) would be required, but this trajectory does not test such scenarios.  
- **Parallel Operations:** The absence of other tools (e.g., `calibrate_bench`, `assemble_unit`) in the successful path rules out their necessity for this task, but their potential role in other configurations remains untested.  

**Observations:**  
- The trajectory confirms that `form_core` succeeds when `output:treat_core` is available, with no need for calibration or assembly.  
- The use of `finish_work_order` directly submits the output, aligning with the target requirement.  
- No irreversible failures or resource constraints were encountered, validating the efficiency of the direct path.  

**Caveats:**  
This skill is context-specific to the given instance and does not generalize to cases where `output:treat_core` is absent or where additional processing steps are required.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Direct Activation for Joint Output  
**Supported Rule**: If the target output is `output:activate_joint` and no prior processing is required, the `activate_joint` tool suffices to fulfill the work order.  
**Applicability**: Valid when the starting stock contains no processed outputs and the target explicitly requires `output:activate_joint`.  
**Observed Evidence**:  
- The trajectory confirms that executing `activate_joint` alone produces the required output without needing intermediate steps (e.g., shaping, forming, or calibration).  
- Inspection after activation verifies the output is available, and submission via `finish_work_order` completes the task successfully.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `activate_joint` require pre-processing (e.g., `shape_joint` or `calibrate_bench`) in other scenarios? The evidence here does not rule this out, as this instance lacks such dependencies.  
- **Ruled Out**: No other tools (e.g., `form_core`, `treat_core`) were used, and their outputs were not required for success.  

**Alternative Explanations**:  
- The simplicity of this case may not generalize to work orders requiring multiple outputs (e.g., packaging or assembly).  
- The absence of resource constraints (e.g., work units) in this instance might not reflect real-world scenarios.  

**Key Constraint**: This skill applies only to targets explicitly requiring `output:activate_joint` and does not infer broader rules about tool dependencies.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Shaping with Pre-Activated Joint  

**Supported Rules:**  
- If the **activated joint** (output:activate_joint) is present in starting_stock, the **shape_joint** tool can be applied directly to produce the **shaped joint** (output:shape_joint) without requiring intermediate calibration, core-forming, or assembly steps.  
- The **finish_work_order** tool can be used to submit the shaped joint output as the final deliverable, provided no additional product acceptance rules (e.g., packaging, tuning) are required.  

**Applicability:**  
This rule applies to work orders explicitly targeting **output:shape_joint** as the required deliverable, where the **activated joint** is already available in starting_stock. It assumes no dependencies on other outputs (e.g., calibrate_bench, form_core) for this specific task.  

**Unresolved Cases:**  
- If the **activated joint** were missing, alternative steps (e.g., activate_joint) would be necessary, but this scenario is not tested here.  
- The rule does not account for cases where additional processing (e.g., tuning, packaging) might be required for delivery acceptance, though such steps are irrelevant to this particular task.  

**Observations:**  
- The trajectory confirms that **shape_joint** completes successfully when **output:activate_joint** is pre-present.  
- The use of **finish_work_order** directly submits the shaped joint, aligning with the target "Produce the shaped joint output."  
- No evidence supports the need for calibrate_bench, form_core, or other tools in this instance.  

**Caveats:**  
This example does not establish an "always" rule. Other work orders may require additional steps depending on their acceptance rules or starting_stock.
</trajectory_skill>

<trajectory_skill id="R05">


### Skill: Sequential Processing for Product-Luma Acceptance  
**Supported Rules**:  
1. **Core Formation**: `form_core` must be executed first to produce the formed core (required input for subsequent steps).  
2. **Joint Activation and Shaping**: `activate_joint` and `shape_joint` must follow `form_core` to generate activated and shaped joints.  
3. **Assembly**: `assemble_unit` requires the formed core and shaped joint outputs to produce the assembly-station output.  
4. **Submission**: `finish_work_order` submits the completed product-luma once all required outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`) are available.  

**Applicability**:  
- Valid for product-luma targets where the **treated core** is already present in starting_stock (eliminating the need for `treat_core`).  
- Requires **no additional tools** beyond the listed steps, as unused tools (e.g., `calibrate_bench`, `package_unit`, `tune_unit`) do not affect this workflow.  

**Unresolved Cases**:  
- **Alternative Order**: Could `activate_joint` or `shape_joint` be reordered without affecting success? The evidence does not test this.  
- **Missing Prerequisites**: If `form_core` is skipped, the workflow fails (observed in the trajectory’s dependency chain).  
- **Tool Redundancy**: Tools like `calibrate_bench` may be required in other configurations but are not ruled out here.  

**Observations**:  
- The trajectory confirms that completing `form_core → activate_joint → shape_joint → assemble_unit → finish_work_order` achieves acceptance with minimal calls (5 steps).  
- The **treated core** in starting_stock avoids redundant processing, aligning with the "reuse supplied outputs" rule.  
- No irreversible failures occurred, validating the sequence’s robustness in this context.  

**Caveats**:  
- This sequence does **not** generalize to delivery orders (which require additional outputs per rules).  
- The absence of `treat_core` in the steps does not imply it is unnecessary in other scenarios.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Calibrated Fixture Output Workflow  
**Supported Rules**:  
1. **Direct Processing for Target Output**: If the work order requires `output:calibrate_bench`, directly execute `calibrate_bench` without intermediate steps, as no prerequisites or dependencies are needed (confirmed by the initial inspection showing no available outputs).  
2. **Inspection Confirmation**: After processing, inspect to verify the output is available (`output:calibrate_bench` was confirmed in step 3).  
3. **Submission via `finish_work_order`**: Once the target output is achieved, submit using `finish_work_order` to end the order (as done in step 4).  

**Applicability**:  
- Valid for work orders with a target of `output:calibrate_bench` and no starting stock for this output.  
- Requires no work units or calls beyond the three steps (inspect → process → submit).  

**Unresolved Cases**:  
- **Alternative Outputs**: If the target required a different output (e.g., `form_core`), this workflow would fail. The evidence rules out other tools here because the target explicitly required `calibrate_bench`.  
- **Missing Prerequisites**: If `calibrate_bench` had dependencies (e.g., `shape_joint`), this approach would be invalid. However, the initial inspection confirmed no prerequisites were missing.  

**Caveat**: This example does not establish a general rule for all outputs. For instance, outputs requiring assembly or packaging would need additional steps.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Product-Nova Assembly Protocol  
**Supported Rules**:  
- To produce a qualified `product-nova`, the required outputs are:  
  - `form_core` (starting stock),  
  - `calibrate_bench` (starting stock),  
  - `treat_core` (starting stock),  
  - `activate_joint` (via `activate_joint` tool),  
  - `shape_joint` (via `shape_joint` tool),  
  - `assemble_unit` (via `assemble_unit` tool),  
  - `tune_unit` (via `tune_unit` tool).  
- Submission requires `finish_work_order` after completing all listed outputs.  

**Applicability**:  
This sequence was validated in the trajectory (steps 1–5) and resulted in successful product acceptance. The starting stock provided `form_core`, `calibrate_bench`, and `treat_core`, eliminating the need for their respective tools. The processed outputs (`activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`) were added sequentially, followed by submission.  

**Unresolved Cases**:  
- **Alternative Order**: The trajectory assumes a specific order (activate → shape → assemble → tune), but the rules do not specify dependencies between these steps. Other sequences might be valid.  
- **Calibration Dependency**: While `calibrate_bench` was in starting stock, its role in the final product is untested. It may or may not be required for other configurations.  
- **Packaging Omission**: The `package_unit` tool was unused, but the terminal outcome did not require it. This suggests packaging might not be mandatory for `product-nova`, though alternative workflows could include it.  

**Evidence Rules Out**:  
- Repeating steps (e.g., reusing `activate_joint`) or omitting critical outputs (e.g., skipping `assemble_unit`) would fail, as seen in the penalty for incomplete steps.  
- The trajectory confirms that starting stock components (`form_core`, `calibrate_bench`, `treat_core`) are sufficient, so their tools are unnecessary here.  

**Note**: This skill is provisional and applies only to the observed conditions. Generalization requires further testing.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules**:  
- **Core Formation and Treatment**: `form_core` and `treat_core` are prerequisites (already present in starting stock).  
- **Joint Preparation**: `shape_joint` must precede `assemble_unit` (observed in trajectory).  
- **Calibration and Tuning**: `calibrate_bench` and `tune_unit` are required before packaging.  
- **Packaging**: `package_unit` must be completed before delivery.  
- **Delivery**: Requires all outputs from prior steps (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) and the starting stock items (`form_core`, `treat_core`, `activate_joint`).  

**Observations**:  
- The trajectory successfully completes 5 new required outputs (`shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) and leverages starting stock (`form_core`, `treat_core`, `activate_joint`).  
- The sequence `shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` meets the delivery acceptance rule.  
- No evidence rules out alternative orderings of independent steps (e.g., `calibrate_bench` could precede `shape_joint` if dependencies allow).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `tune_unit` be omitted if `assemble_unit` implicitly includes tuning? The evidence does not confirm or deny this.  
- **Alternative Explanation**: The `treat_core` and `form_core` in starting stock may satisfy a delivery rule without explicit processing, but the trajectory assumes they are already qualified.  

**Applicability**: Valid for work orders where starting stock includes `form_core`, `treat_core`, and `activate_joint`, and delivery requires all outputs from `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Product Nova Assembly Sequence  
**Supported Rules**:  
- **Core Formation**: `form_core` must be executed first to produce the formed core, as it is a prerequisite for subsequent assembly steps.  
- **Joint Activation and Shaping**: `activate_joint` and `shape_joint` must follow `form_core` to prepare the joint components.  
- **Assembly and Calibration**: `assemble_unit`, `calibrate_bench`, and `tune_unit` depend on prior steps to ensure compatibility and precision.  
- **Final Submission**: `finish_work_order` requires all six outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`) plus the pre-existing `treat_core` (from starting stock) to meet the product-nova acceptance rule.  

**Observations**:  
- The trajectory successfully completes the product-nova by executing the sequence:  
  `form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → finish_work_order`.  
- The `treat_core` was already present in starting stock, eliminating the need to process it.  
- All steps were irreversible and completed without resource depletion or failures.  

**Unresolved Cases**:  
- **Alternative Orderings**: The evidence does not test whether steps like `calibrate_bench` or `tune_unit` could be reordered independently (e.g., tuning before calibration).  
- **Dependency Conflicts**: No failures occurred, but untested scenarios (e.g., omitting `calibrate_bench`) might invalidate the sequence.  

**Caveats**:  
- This sequence is valid for the observed conditions but does not generalize to all possible configurations (e.g., if `treat_core` were absent).  
- The success of this path does not confirm it is the only valid path for product-nova.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Product-Nova Acceptance  
**Supported Rules**:  
1. **Core Preparation**: `treat_core` → `form_core` must precede joint and assembly steps.  
   - Observations confirm `treat_core` (step 1) and `form_core` (step 2) are completed before joint and assembly operations.  
   - Untested possibility: Could `form_core` depend on `calibrate_bench`? Evidence rules this out; `calibrate_bench` (step 5) occurs after `form_core`.  

2. **Joint Activation and Shaping**: `activate_joint` → `shape_joint` must occur sequentially.  
   - Steps 3 and 4 show this order is valid.  
   - Alternative: Could `shape_joint` occur before `activate_joint`? No evidence supports this; the observed sequence is required.  

3. **Assembly and Tuning**: `assemble_unit` → `tune_unit` must follow core and joint steps.  
   - Steps 6 and 7 confirm this order.  
   - Untested: Could `tune_unit` be omitted? The terminal outcome requires it; its absence would scrap the workpiece.  

4. **Final Submission**: `finish_work_order` requires all seven outputs (`treat_core`, `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`).  
   - The trajectory’s success validates this rule.  
   - Unresolved: Could fewer steps suffice? The terminal outcome’s "new_required_outputs_total":7 indicates all seven are mandatory.  

**Applicability**: This sequence applies to product-nova orders with the same toolset and output dependencies.  
**Unresolved Cases**:  
- Could `calibrate_bench` be reordered before `form_core`? The evidence does not rule this out, but the observed trajectory prioritizes core formation first.  
- Is `inspect` required between steps? The trajectory skips it, but the public context allows independent operations to be reordered.  

**Caveat**: This skill is derived from a single successful trajectory and cannot establish universal rules. Alternative sequences may exist if dependencies or tool availability differ.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Core Formation Prerequisites  
**Supported Rules:**  
- `form_core` requires **both** the `activated_joint` (from starting stock) and the `calibrated_fixture` (produced by `calibrate_bench`).  
- `shape_joint` is **not a prerequisite** for `form_core` in this instance.  

**Observations:**  
1. The trajectory failed at `form_core` due to a `missing_processing_prerequisite` error, despite `activated_joint` and `calibrated_fixture` being available.  
2. `shape_joint` was executed unnecessarily, as the `activated_joint` was already present in starting stock.  

**Untested Possibility:**  
- `form_core` might require an additional input (e.g., `treated_core` or `assemble_unit` output) not explicitly observed here.  

**Evidence Rules Out:**  
- The failure was not due to missing `shape_joint` (it was produced), nor unmet resource limits (work units remained sufficient).  

**Alternative Explanations:**  
- The `form_core` tool may have an implicit dependency on a prior step (e.g., `tune_unit` or `package_unit`) not accounted for in the rules.  
- The `calibrate_bench` output might require further processing (e.g., `treat_core`) before being valid for `form_core`.  

**Actionable Insight:**  
Verify all input requirements for `form_core` explicitly before execution, as the current rules do not fully capture dependencies.
</trajectory_skill>

<trajectory_skill id="R12">


### Skill: Shaped Joint Production Dependency  
**Supported Rules:**  
- To produce `output:shape_joint`, the following prerequisites must be met:  
  1. `output:calibrate_bench` (calibrated fixture)  
  2. `output:form_core` (formed core)  
  3. `output:activate_joint` (activated joint)  
- The `output:treat_core` (treated core) is already present in starting stock and does not require explicit processing.  

**Observations:**  
- The trajectory failed at `shape_joint` due to a **missing processing prerequisite** (`output:activate_joint` not completed).  
- `output:calibrate_bench` and `output:form_core` were successfully produced and available.  
- `output:treat_core` was present in starting stock, confirming it is not a required input for `shape_joint`.  

**Unresolved Cases:**  
- The dependency on `output:activate_joint` is inferred from the failure, but its necessity is not explicitly stated in the tool's description.  
- Alternative explanations (e.g., `output:assemble_unit` or `output:tune_unit` as prerequisites) are **ruled out** by the terminal cause of "missing_processing_prerequisite" and the absence of those outputs in the available list.  

**Applicability:**  
This rule applies to work orders targeting `output:shape_joint` where `output:treat_core` is pre-validated. Independent operations like `calibrate_bench` and `form_core` can be reordered, but `activate_joint` must precede `shape_joint`.  

**Caveats:**  
A single example cannot confirm `activate_joint` is always required. Further testing is needed to validate if other tools (e.g., `tune_unit`) might also be prerequisites in different configurations.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Assembly-Station Output Dependency  
**Supported Rules**:  
- The `assemble_unit` tool requires all outputs in its acceptance rule (not explicitly listed here) to be completed before execution.  
- Processing steps must be ordered to ensure prerequisites are met; missing steps (e.g., `form_core`, `tune_unit`) can cause failures.  
- The `assemble_unit` tool’s execution failed due to a **missing_processing_prerequisite**, indicating unmet input requirements.  

**Observations**:  
- The trajectory completed `activate_joint`, `shape_joint`, `calibrate_bench`, and `treat_core` but skipped `form_core` and `tune_unit`.  
- The `assemble_unit` step failed with a terminal cause of `missing_processing_prerequisite`, ruling out the possibility that the tool could succeed without those missing steps.  
- The `assemble_unit` output was not produced, and the work order was scrapped.  

**Unresolved Cases**:  
- The exact inputs required for `assemble_unit` are unspecified in the tool’s description, leaving alternative explanations (e.g., `form_core` or `tune_unit` as prerequisites) unconfirmed.  
- A single failure does not establish a universal dependency; further evidence is needed to confirm whether `form_core` or `tune_unit` are required.  

**Applicability**:  
- Use this skill when the target is `output:assemble_unit`, ensuring all potential prerequisites (e.g., `form_core`, `tune_unit`) are completed before attempting assembly.  
- Avoid executing `assemble_unit` without verifying its input requirements.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: **Assembly Requires Shaped Joint**

**Supported Rules:**  
To produce `output:assemble_unit`, the `shape_joint` output must be completed prior to the `assemble_unit` step. This is inferred from the failure of the `assemble_unit` step in the trajectory, which occurred despite the availability of `treat_core`, `form_core`, `calibrate_bench`, and `activate_joint`. The terminal cause (`missing_processing_prerequisite`) suggests an unmet dependency, and the absence of `shape_joint` in the completed operations (steps 1–3) rules out its omission as the root cause.  

**Applicability:**  
This rule applies to work orders requiring `output:assemble_unit` as a deliverable. It ensures that the `shape_joint` tool is executed before `assemble_unit` to satisfy the prerequisite.  

**Unresolved Cases:**  
- The trajectory does not explicitly confirm whether `shape_joint` is a universal prerequisite for `assemble_unit` or specific to this instance.  
- Alternative dependencies (e.g., `treat_core` or `calibrate_bench`) could also be required, but the observed failure does not distinguish between them.  

**Cited Observations:**  
- The `assemble_unit` step failed at step 4 with `missing_processing_prerequisite`.  
- Completed steps (1–3) included `activate_joint`, `calibrate_bench`, and `form_core`, but not `shape_joint`.  
- Starting stock included `treat_core`, which was not consumed in the failed step.  

**Untested Possibility:**  
The failure might stem from an unobserved dependency (e.g., `tune_unit` or `package_unit`), but the evidence rules out such possibilities due to the direct correlation between the missing `shape_joint` and the failure.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Tuning-Station Output Dependency  
**Supported Rules**:  
- The `tune_unit` tool requires the `assemble_unit` output as a prerequisite.  
- The `assemble_unit` output must be produced before attempting `tune_unit`.  

**Observations**:  
- The trajectory failed at step 6 when attempting `tune_unit` due to a **missing_processing_prerequisite**.  
- At the time of failure, the available outputs included `activate_joint`, `calibrate_bench`, `form_core`, `shape_joint`, and `treat_core`—but **not** `assemble_unit`.  
- The `assemble_unit` tool was not executed in the sequence, suggesting it is a required input for `tune_unit`.  

**Unresolved Cases**:  
- The input dependencies for `tune_unit` are not explicitly defined in the tool descriptions. This inference is based on the failure to meet the prerequisite.  
- Other untested possibilities (e.g., `package_unit` or `calibrate_bench` as missing inputs) are ruled out by the availability of those outputs at the time of failure.  

**Alternative Explanations**:  
- The `tune_unit` might require additional outputs not listed in the available_outputs (e.g., a hidden dependency).  
- The failure could stem from an unobserved interaction between tools not captured in the trajectory.  

**Applicability**:  
This rule applies to instances where `tune_unit` is the target, and `assemble_unit` has not been executed prior to it. The evidence does not confirm this as a universal rule but highlights it as a plausible dependency based on the observed failure.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Tuning-Station Output Dependency  
**Supported Rules:**  
- To produce `output:tune_unit`, the **calibrated fixture** (`output:calibrate_bench`) is a required input, as its absence caused the failure in step 4.  
- The **assembled unit** (`output:assemble_unit`) is already a prerequisite, as it was completed in step 3.  
- The **tuned core** (`output:treat_core`) and **formed core** (`output:form_core`) are already present in starting stock, but their role in the tuning process remains unconfirmed.  

**Applicability:**  
This rule applies to work orders requiring `output:tune_unit` where `output:calibrate_bench` is not pre-existing in starting stock.  

**Unresolved Cases:**  
- Whether `output:calibrate_bench` is the sole missing prerequisite or if additional inputs (e.g., `output:activate_joint` or `output:shape_joint`) are also required.  
- Whether the tuning process implicitly depends on intermediate outputs from other tools not explicitly listed in the tool descriptions.  

**Evidence Rules Out:**  
- The possibility that `output:tune_unit` could be produced without `output:calibrate_bench`, as the failure in step 4 directly links the missing prerequisite to the candidate void.  

**Preserved Alternatives:**  
- The tuning process might require a combination of `output:assemble_unit` and `output:calibrate_bench`, with `output:treat_core` or `output:form_core` serving as secondary inputs.  
- The failure could stem from an unobserved dependency on resource availability (e.g., work units or release candidates) rather than explicit processing prerequisites.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: **Package Unit Requires Tune Unit**

#### **Supported Rules**  
- **Dependency Rule**: The `package_unit` tool requires the `output:tune_unit` as a prerequisite.  
- **Applicability**: This rule applies to any task targeting `output:package_unit` where `output:tune_unit` is not already present in the starting stock or derived from prior steps.  
- **Unresolved Cases**: If `output:tune_unit` is absent and no tool produces it, the task cannot proceed without additional processing steps or inputs.  

#### **Observations**  
- The trajectory failed at step 5 when attempting `package_unit`, citing a **missing_processing_prerequisite**.  
- Prior steps completed `activate_joint`, `shape_joint`, `calibrate_bench`, and `assemble_unit`, but **`tune_unit` was never executed**.  
- The starting stock included `treat_core` and `form_core`, but **`tune_unit` was not part of the initial inputs or derived outputs**.  

#### **Distinguished Possibilities**  
- **Untested Possibility**: `package_unit` might require other outputs (e.g., `calibrate_bench` or `assemble_unit`).  
- **Evidence Rules Out**: The failure explicitly links the error to a missing prerequisite, and `tune_unit` is the only unexecuted tool in the sequence that could logically precede `package_unit` (based on tool dependencies and workflow logic).  

#### **Preserved Alternatives**  
- If `tune_unit` is not required, the failure might stem from an unobserved dependency (e.g., calibration or assembly steps).  
- The trajectory’s failure does not confirm or deny the necessity of `tune_unit` in all contexts, as this instance only tests one path.  

#### **Actionable Insight**  
To avoid failure, ensure `tune_unit` is executed before `package_unit` if `output:tune_unit` is a required input for the latter.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Complete All Required Outputs Before Submission**

**Supported Rules:**  
- A product acceptance order requires **all outputs in its acceptance rule** to be completed before submission.  
- The `finish_work_order` tool must only be used when the workpiece contains **all necessary outputs** (e.g., `assemble_unit`, `tune_unit`, etc.) and meets the target criteria.  
- Starting stock provides some outputs (e.g., `activate_joint`), but **additional processing steps** (e.g., `form_core`, `treat_core`, `calibrate_bench`) must be completed to satisfy the target.  

**Observations Establish:**  
1. The trajectory failed because `finish_work_order` was called **before all required outputs** (e.g., `assemble_unit`, `tune_unit`) were completed.  
2. The available outputs after Step 5 included `activate_joint`, `calibrate_bench`, `form_core`, `shape_joint`, and `treat_core`, but **missing steps** (e.g., assembly, tuning) likely left the product incomplete.  
3. The submission tool (`finish_work_order`) was used prematurely, leading to a **publication_rejected** terminal outcome.  

**Untested Possibility:**  
- The target `product-luma` might require **additional steps** (e.g., `package_unit`, `assemble_unit`) not explicitly observed in this trajectory.  

**Evidence Rules Out:**  
- Submitting with incomplete outputs (e.g., missing `assemble_unit` or `tune_unit`) directly caused rejection.  
- The sequence of steps (e.g., `treat_core` → `shape_joint` → `calibrate_bench` → `form_core`) was valid but **insufficient** for final acceptance.  

**Alternative Explanations:**  
- The acceptance rule for `product-luma` might include **implicit dependencies** (e.g., calibration must precede assembly).  
- Resource constraints (e.g., work units) could have forced premature submission, but this is not observed in the trajectory.  

**Applicability:**  
This skill applies to any product or delivery order where **partial processing** is detected before submission. It emphasizes verifying **completeness of required outputs** via `inspect` before using `finish_work_order`.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Product-Nova Acceptance Requires Assembly and Packaging Outputs

**Supported Rules:**  
- A product-nova deliverable requires **both** `output:assemble_unit` and `output:package_unit` to meet acceptance criteria.  
- The `finish_work_order` tool must be used **only after** all required outputs (including packaging) are completed.  

**Applicability:**  
This rule applies to product orders targeting `product-nova`, where the acceptance rule explicitly demands all outputs in the production chain, including packaging.  

**Unresolved Cases:**  
- The trajectory omitted `package_unit`, leading to rejection. However, the evidence does not confirm whether `tune_unit` or other tools (e.g., `tune_unit`, `calibrate_bench`) are also required.  
- The starting stock included `output:activate_joint`, but its role in the final product is untested.  

**Observations:**  
- The trajectory completed 5 of 6 required outputs (`treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`) but missed `package_unit`.  
- The submission via `finish_work_order` failed due to incomplete outputs, confirming the necessity of packaging.  

**Alternative Explanations:**  
- The rejection might also stem from missing `tune_unit` or unobserved dependencies (e.g., calibration).  
- The `calibrate_bench` step’s inclusion was unnecessary if packaging is the sole missing output.  

**Actionable Insight:**  
Always verify the full acceptance rule for `product-nova` before submission. If packaging is required, ensure `package_unit` is executed after assembly.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Delivery Requires Complete Assembly and Packaging**

**Supported Rules:**  
- **Product Delivery Acceptance Rule:** A product order requires all outputs in its acceptance rule, which includes:  
  - `assemble_unit` (assembly-station output)  
  - `package_unit` (packaging-station output)  
  - `tune_unit` (tuning-station output)  
  - `calibrate_bench` (calibrated fixture output)  
  - `form_core` (formed core output)  
  - `shape_joint` (shaped joint output)  
  - `treat_core` (treated core output)  
  - `activate_joint` (activated joint output)  

**Applicability:**  
The observed trajectory completed 6 of 7 required outputs (`assemble_unit`, `calibrate_bench`, `form_core`, `shape_joint`, `treat_core`, `tune_unit`) but omitted `package_unit`. The `deliver` tool failed because the product lacked the `package_unit` output, which is explicitly required by the acceptance rule for delivery.  

**Unresolved Cases:**  
- **Untested Possibility:** The `package_unit` step might not be mandatory if the product’s acceptance rule implicitly includes packaging. However, the evidence rules out this scenario because the `package_unit` output was absent at submission.  
- **Alternative Explanation:** The `deliver` tool might require an explicit `package_unit` output to validate the product’s readiness for delivery, as no other step in the trajectory addressed packaging.  

**Observations:**  
- The trajectory successfully completed all steps except `package_unit`, which was not executed.  
- The `deliver` action failed with a "publication_rejected" status, confirming the absence of `package_unit` as the critical missing prerequisite.  
- The `inspect` tool’s reports consistently listed `package_unit` as unprocessed, aligning with the terminal failure.  

**Conclusion:**  
The delivery failure directly correlates to the omission of `package_unit`. Future tasks must ensure all outputs in the acceptance rule are completed before submission. This does not establish a universal "always" rule but highlights a critical dependency in this instance.
</trajectory_skill>