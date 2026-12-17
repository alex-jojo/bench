<trajectory_skill id="R01">


### Provisional Skill: Direct Treated Core Production  
**Supported Rule**: For a work order targeting `output:treat_core` with no prior processing, directly applying the `treat_core` tool suffices to meet the deliverable, followed by inspection and submission.  
**Applicability**: Valid when starting_stock indicates no prior operations and the target requires only `output:treat_core`.  
**Observed Validity**: Confirmed in this instance: `treat_core` was executed without prerequisites, produced the required output, and enabled successful submission via `finish_work_order`.  
**Unresolved Cases**:  
- **Alternative Path**: If starting_stock included intermediate steps (e.g., `form_core` or `calibrate_bench`), this sequence might not apply.  
- **Untested Possibility**: Could `treat_core` depend on undetected inputs (e.g., a calibrated bench)? The evidence does not rule this out, as the trajectory omitted such steps.  
**Caveat**: This example does not establish a universal rule; other workflows may require additional processing.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Formed Core Production Workflow  
**Supported Rules:**  
1. **Prerequisite Dependency:** The `form_core` tool requires the `treated_core` output as an input (already present in starting_stock).  
2. **Inspection Validation:** After executing `form_core`, an inspection confirms the availability of `output:form_core` and `output:treat_core` (no additional steps needed for `treat_core`).  
3. **Submission Rule:** For a local order targeting `output:form_core`, use `finish_work_order` upon successful production, as `deliver` is reserved for product/delivery orders requiring multiple outputs.  

**Applicability:**  
- Valid for work orders with a target of `output:form_core` and starting_stock containing `output:treat_core`.  
- Requires exactly one call to `form_core` and one call to `finish_work_order` (no intermediate steps needed).  

**Unresolved Cases:**  
- **Alternative Tool Order:** If `calibrate_bench` or other tools were required, the evidence does not confirm their necessity here.  
- **Resource Constraints:** The trajectory does not test scenarios with insufficient work units (e.g., `work_units` dropped below 1 during processing).  

**Cited Observations:**  
- `form_core` succeeded with `output:form_core` and `output:treat_core` available post-processing.  
- `finish_work_order` accepted the target without requiring additional outputs, confirming it is the correct submission tool for this scope.  

**Note:** This skill is specific to the observed case and does not generalize to orders requiring multiple outputs (e.g., packaging or assembly).
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Direct Activation for Joint Output  
**Supported Rule**: When the target is to produce `output:activate_joint`, directly invoke the `activate_joint` tool without prerequisite processing. This is validated by the trajectory where `activate_joint` alone fulfilled the requirement, leading to successful submission.  

**Observations**:  
- **Confirmed**: The `activate_joint` tool produces the required output (`output:activate_joint`) without needing intermediate steps (e.g., calibration, shaping, or core-forming).  
- **Resource Use**: Consumed 1 work unit and 1 call, leaving 23 work units and 28 calls remaining.  
- **Submission Validity**: The `finish_work_order` tool accepted the output as complete, confirming it met the deliverable criteria.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `activate_joint` require hidden prerequisites in other contexts (e.g., a calibrated bench or treated core)? This instance does not observe such dependencies.  
- **Alternative Explanations**: The trajectory’s success might depend on the specific starting stock (`No listed processing operation has been performed`), which may not generalize to all scenarios.  

**Applicability**: Valid for work orders explicitly targeting `output:activate_joint` with no conflicting rules. Not a universal rule due to limited evidence.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Shaping from Activated Joint  
**Supported Rules**:  
- If the `output:activate_joint` is present in starting_stock, the `shape_joint` tool can be applied directly to produce `output:shape_joint` without requiring intermediate steps like `calibrate_bench`, `form_core`, or `treat_core`.  
- The `finish_work_order` tool can be used immediately after `shape_joint` completes, as the target output is achieved.  

**Observations**:  
- The trajectory confirms that `shape_joint` succeeds when `output:activate_joint` is available (step 2), and the final submission via `finish_work_order` is valid (step 4).  
- No other tools are used, and the workflow avoids unnecessary steps, aligning with the "fewest calls" instruction.  

**Untested Possibility**:  
- Other workflows might require additional steps (e.g., calibration or core treatment) for different deliverables, but this case does not necessitate them.  

**Unruled Cases**:  
- If `output:activate_joint` were absent, alternative processes (e.g., `activate_joint`) would be required, but this scenario is not observed here.  
- The rule does not generalize to all deliverables (e.g., assembly or packaging), which may depend on additional inputs.  

**Citation**:  
- Step 2 confirms `shape_joint` produces the target output directly from `output:activate_joint`.  
- Step 4’s successful submission validates the workflow’s completeness.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Product-Orion Assembly Sequence  
**Supported Rules:**  
- **Required Processing Order:**  
  1. `form_core` (to produce `output:form_core`)  
  2. `assemble_unit` (to produce `output:assemble_unit`)  
  3. `activate_joint` (to produce `output:activate_joint`)  
  4. `shape_joint` (to produce `output:shape_joint`)  
  5. `calibrate_bench` (to produce `output:calibrate_bench`)  
  6. `tune_unit` (to produce `output:tune_unit`)  
  7. `finish_work_order` (to submit the product-orion).  

**Applicability:**  
This sequence applies when the starting stock includes `output:treat_core` (already present) and no other prerequisites are missing. The observed trajectory confirms that `treat_core` does not require additional processing in this case.  

**Unresolved Cases:**  
- **Untested Possibility:** If `treat_core` were absent from starting stock, would it need to be processed (e.g., via `treat_core` tool)? The evidence does not address this.  
- **Alternative Explanation:** The `treat_core` might be a hidden prerequisite for `form_core` or another step, but the trajectory does not confirm this.  

**Observations:**  
- The trajectory successfully completes the work order in 7 steps, reusing `treat_core` from starting stock.  
- `treat_core` is not explicitly used in any processing step, indicating it is either a pre-existing input or not required for product-orion in this context.  
- The sequence avoids unnecessary steps (e.g., `package_unit`, `deliver`) by aligning with the `finish_work_order` submission tool.  

**Note:** This skill is provisional and applies only to the observed conditions. Generalization to other scenarios requires further validation.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Calibrated Fixture Production Sequence  
**Supported Rules:**  
- To produce the **calibrated fixture output** (`output:calibrate_bench`), the following steps must be executed in sequence:  
  1. **Activate the joint** (`activate_joint`) to generate `output:activate_joint`.  
  2. **Shape the joint** (`shape_joint`) to generate `output:shape_joint`.  
  3. **Calibrate the bench** (`calibrate_bench`) to generate `output:calibrate_bench`.  
- **Submission** requires using `finish_work_order` once all required outputs are available.  

**Observations Establish:**  
- The trajectory confirms that `activate_joint` and `shape_joint` were completed before `calibrate_bench`, implying a dependency chain.  
- The target (`output:calibrate_bench`) was achieved in 3 steps, with no irreversible failures.  
- The submission tool `finish_work_order` was correctly applied to finalize the work order.  

**Untested Possibilities vs. Ruled Out Cases:**  
- **Untested:** Alternative sequences (e.g., skipping `activate_joint`) might still work in other contexts, but this case does not validate or invalidate them.  
- **Ruled Out:** Reordering steps (e.g., calibrating before shaping) would violate the observed dependency, as the calibration step in this case required prior joint activation and shaping.  

**Alternative Explanations:**  
- The dependency on `activate_joint` and `shape_joint` could be a coincidental artifact of this specific instance, not a universal rule.  
- The `calibrate_bench` tool might implicitly require those outputs as inputs, even if not explicitly stated in its description.  

**Applicability:**  
This skill applies to work orders targeting `output:calibrate_bench` where the observed dependency chain holds. It does not generalize to other outputs or workflows.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Sequential Processing for Product Acceptance  
**Supported Rules:**  
- **Core Formation and Treatment:** `form_core` and `treat_core` must precede `assemble_unit` to produce a valid core assembly.  
- **Joint and Fixture Prerequisites:** `shape_joint` and `calibrate_bench` (already in starting stock) are foundational for subsequent steps.  
- **Final Submission:** `finish_work_order` requires all outputs from `tune_unit`, `form_core`, `treat_core`, and `assemble_unit` to meet the "product-orion" acceptance rule.  

**Applicability:**  
This sequence is valid for product acceptance when starting stock includes `shape_joint`, `activate_joint`, and `calibrate_bench`. The steps ensure all required outputs are generated before submission.  

**Unresolved Cases:**  
- **Alternative Orderings:** Could `tune_unit` or `treat_core` be reordered without compromising success? The evidence does not test this.  
- **Missing Prerequisites:** If `form_core` or `treat_core` were omitted, the acceptance rule would fail (untested).  
- **Resource Constraints:** The trajectory assumes sufficient work units (24 → 20 spent); failures due to resource exhaustion are not observed here.  

**Observations:**  
- The trajectory confirms that completing `tune_unit`, `treat_core`, `form_core`, and `assemble_unit` in sequence, followed by `finish_work_order`, achieves success.  
- No irreversible failures occurred, and the submission tool was correctly applied.  

**Caveats:**  
This skill is provisional and applies only to the observed conditions. Other configurations (e.g., missing starting stock, different acceptance rules) may require adjustments.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules:**  
1. **Dependency Chain:** If the starting stock includes `treated_core`, `formed_core`, and `activated_joint`, the sequence `shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` is required to meet the delivery target.  
2. **Acceptance Condition:** The `deliver` tool can be used only after all outputs in the product acceptance rule (implied by the terminal success) are available.  

**Observations Establish:**  
- The trajectory confirms that the listed steps complete successfully with the given starting stock, consuming 5 work units and 6 calls.  
- The `deliver` tool succeeds when the workpiece includes outputs from `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` (alongside the pre-existing core and joint outputs).  

**Untested Possibility:**  
- A different order of independent operations (e.g., `tune_unit` before `calibrate_bench`) might still work, but this trajectory does not test such alternatives.  

**Evidence Rules Out:**  
- Reusing pre-existing outputs (e.g., skipping `shape_joint` if `activated_joint` is present) would fail, as the trajectory explicitly includes `shape_joint` as a required step.  

**Alternative Explanations:**  
- The success could depend on unobserved constraints (e.g., timing or resource limits), but the trajectory provides no evidence to rule out this possibility.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules:**  
- **Dependency Chain:** The trajectory establishes that forming the core (`form_core`), assembling (`assemble_unit`), shaping the joint (`shape_joint`), calibrating the bench (`calibrate_bench`), tuning the unit (`tune_unit`), and packaging (`package_unit`) are required in sequence to generate the outputs needed for delivery. These steps build progressively toward the final `deliver` action.  
- **Starting Stock:** The activated joint and treated core are pre-supplied, eliminating the need to reprocess them.  
- **Final Submission:** The `deliver` tool is valid only after all intermediate outputs (excluding the pre-supplied ones) are completed.  

**Observations:**  
- The trajectory successfully completes all steps without irreversible failures, confirming the validity of the sequence.  
- The `deliver` action is accepted, indicating that the product meets the delivery acceptance rule (all required outputs present).  

**Unresolved Cases:**  
- **Alternative Orderings:** While the trajectory uses a specific sequence, independent operations (e.g., `calibrate_bench` vs. `tune_unit`) could theoretically be reordered if their dependencies are satisfied. However, this instance does not test such alternatives.  
- **Unobserved Dependencies:** The absence of failures does not confirm that all possible step orderings are valid; some dependencies may remain unexplored.  

**Caveats:**  
- A single successful trajectory cannot establish universal rules (e.g., "always perform `calibrate_bench` before `tune_unit`").  
- The pre-supplied `activated_joint` and `treat_core` reduce the need to reprocess these outputs, but their presence does not invalidate other workflows requiring them.  

This skill applies to workflows where pre-supplied components and a fixed dependency chain are required for delivery, but alternative step orderings may exist for independent operations.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules**:  
1. **Core Treatment First**: `treat_core` must precede `form_core` and `assemble_unit` to ensure the core is prepared for assembly.  
2. **Joint Preparation**: `shape_joint` and `tune_unit` must occur before `assemble_unit` to finalize joint functionality.  
3. **Calibration Dependency**: `calibrate_bench` must be completed before `tune_unit` to ensure tuning accuracy.  
4. **Assembly and Packaging**: `assemble_unit` requires `form_core`, `shape_joint`, and `tune_unit` as prerequisites. `package_unit` must follow all assembly steps.  
5. **Submission**: `deliver` requires all intermediate outputs (`assemble_unit`, `package_unit`, and `activate_joint` from starting stock) to meet delivery acceptance rules.  

**Observations**:  
- The trajectory successfully completed all steps in the order: `treat_core` → `shape_joint` → `calibrate_bench` → `tune_unit` → `form_core` → `assemble_unit` → `package_unit` → `deliver`.  
- The starting stock provided `activate_joint`, which was not explicitly used in the steps but was implicitly required for `assemble_unit` (as it is a prerequisite for assembly).  
- The sequence avoids redundant steps (e.g., `activate_joint` was not reprocessed).  

**Untested Possibilities**:  
- Alternative ordering of `calibrate_bench` and `tune_unit` might still work if calibration precedes tuning.  
- Skipping `calibrate_bench` could be viable if tuning compensates, but the evidence here rules out this possibility.  

**Unresolved Cases**:  
- The role of `activate_joint` in `assemble_unit` is inferred but not explicitly confirmed.  
- The necessity of `treat_core` before `form_core` is validated here but could vary in other contexts.  

This skill applies to workflows where the target deliverable requires sequential core treatment, joint shaping, calibration, and assembly, with packaging and delivery as final steps.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Forming the Core Requires Treated Core and Shaped Joint  
**Supported Rules**:  
- `form_core` requires `treat_core` and `shape_joint` as prerequisites.  
- `shape_joint` must be executed before `form_core` (observed in the trajectory).  
- `calibrate_bench` and `tune_unit` are independent operations not directly required for `form_core` (evidence rules out their necessity for this task).  

**Observations**:  
- The trajectory failed at `form_core` due to a **missing_processing_prerequisite** (terminal cause).  
- `treat_core` was not executed, while `shape_joint` was completed.  
- `calibrate_bench` and `tune_unit` were performed but are not explicitly linked to `form_core` in the rules.  

**Unresolved Cases**:  
- Whether `calibrate_bench` or `tune_unit` are indirectly required for `form_core` (alternative explanation).  
- If `treat_core` is always mandatory for `form_core` (this case confirms it, but generalization requires further evidence).  

**Applicability**:  
- Use `treat_core` and `shape_joint` before `form_core` for this task.  
- Avoid unnecessary steps like `calibrate_bench` or `tune_unit` unless explicitly required by other rules.  

**Citation**:  
- The failure in the trajectory (`form_core` voided due to missing prerequisites) directly links the absence of `treat_core` to the error.  
- `shape_joint` was completed but did not suffice for `form_core`, confirming the need for `treat_core`.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Shaped Joint Production via Treated Core  

**Supported Rules:**  
- **Direct Use of Treated Core:** The `shape_joint` tool requires the `treated_core` output as a prerequisite (inferred from starting_stock and failure in trajectory R12).  
- **Excluded Steps:** Processing `form_core` or `assemble_unit` is unnecessary for `shape_joint` if `treated_core` is already available.  
- **Dependency Order:** `treated_core` must be present before invoking `shape_joint`.  

**Observations:**  
- Trajectory R12 failed when attempting `shape_joint` after `form_core` and `assemble_unit`, indicating these steps were irrelevant or conflicting.  
- The starting_stock explicitly stated `treated_core` was pre-existing, suggesting it is a direct input for `shape_joint`.  

**Unresolved Cases:**  
- **Alternative Path:** Could `shape_joint` require additional steps (e.g., calibration or tuning) not observed in this instance?  
- **Tool Dependencies:** Are there unlisted inputs for `shape_joint` (e.g., `calibrate_bench` or `tune_unit`) that might be required in other contexts?  

**Caveats:**  
- This skill applies only when `treated_core` is pre-existing. If `treated_core` is absent, `form_core` or `treat_core` may be necessary (but not tested here).  
- The failure in R12 does not confirm `shape_joint` cannot use `form_core` or `assemble_unit` in other scenarios.  

**Recommendation:**  
Prioritize `treated_core` availability before invoking `shape_joint`. Avoid unnecessary steps like `form_core` or `assemble_unit` unless their outputs are explicitly required by downstream tools.
</trajectory_skill>

<trajectory_skill id="R13">


### Skill: Form Core as Prerequisite for Assembly  
**Supported Rules**:  
- **Rule**: `assemble_unit` requires `form_core` as an input.  
- **Applicability**: This rule applies when the target is to produce `output:assemble_unit`, and `form_core` has not been completed.  
- **Observations**:  
  - The trajectory failed at `assemble_unit` due to a `missing_processing_prerequisite` error, despite completing `treat_core`, `shape_joint`, `calibrate_bench`, and `tune_unit`.  
  - The starting stock included `activate_joint` but not `form_core`, which was not executed in the sequence.  
  - The failure rules out the possibility that `form_core` is unnecessary for `assemble_unit`.  

**Unresolved Cases**:  
- **Alternative**: `assemble_unit` might require additional prerequisites (e.g., `treat_core` or `calibrate_bench`), but the evidence does not confirm this.  
- **Untested Possibility**: The order of `form_core` relative to other steps (e.g., `treat_core`) may affect success, but this requires further validation.  

**Preserved Constraints**:  
- Independent operations like `shape_joint` or `calibrate_bench` can be performed in parallel or reordered, but `form_core` must precede `assemble_unit`.  
- The `assemble_unit` step cannot succeed without `form_core`, regardless of other completed outputs.  

**Citation**:  
- The terminal cause of the trajectory (`missing_processing_prerequisite`) directly links to the absence of `form_core` when attempting `assemble_unit`.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Calibrate Bench Prerequisites  
**Supported Rules:**  
- `calibrate_bench` requires the **treated core** (already in starting stock) and **formed core** (produced by `form_core`) as prerequisites.  
- Independent operations like `form_core`, `assemble_unit`, and `activate_joint` must complete before `calibrate_bench` can proceed.  

**Applicability:**  
- Valid if the workpiece has **treated_core** and **formed_core** outputs.  
- Invalid if `calibrate_bench` is attempted without these inputs, leading to a **missing_processing_prerequisite** error.  

**Unresolved Cases:**  
- The trajectory failed despite `form_core` and `treated_core` being present. This suggests an **untested possibility** that `calibrate_bench` may require additional inputs (e.g., `assemble_unit` or `activate_joint` outputs) not explicitly stated in the tool description.  
- The evidence rules out a missing `treated_core` or `formed_core`, as both were confirmed in `available_outputs` before the failed calibration step.  

**Preserved Alternatives:**  
- The failure might stem from an unobserved dependency (e.g., a hidden prerequisite or order-sensitive rule).  
- The calibration tool’s description may omit required inputs, necessitating further validation.  

**Observation Summary:**  
The calibration failed due to a prerequisite error, but the observed outputs (`form_core`, `treat_core`, `assemble_unit`, `activate_joint`) were all present. This indicates the rule is **not sufficient** to guarantee success, and additional steps or inputs may be required.
</trajectory_skill>

<trajectory_skill id="R15">


### Skill: Tuning-Station Output Dependency  
**Supported Rules:**  
- The `tune_unit` tool requires all outputs from prior steps (`assemble_unit`, `shape_joint`, `form_core`, `treat_core`, and `activate_joint`) to be completed.  
- A missing prerequisite in the `tune_unit` step (observed as "missing_processing_prerequisite") invalidates the workpiece, even if all listed outputs are available.  

**Observations:**  
- Steps 1–5 successfully produced `output:treat_core`, `form_core`, `activate_joint`, `assemble_unit`, and `shape_joint`.  
- Step 6 attempted `tune_unit` but failed due to a prerequisite error, leading to a scrapped workpiece.  

**Unresolved Cases:**  
- The failure suggests an untested dependency for `tune_unit` not explicitly stated in tool descriptions (e.g., sequence constraints or hidden inputs).  
- The evidence rules out a missing input (all required outputs were available), but confirms an irreparable failure during `tune_unit` execution.  

**Alternative Explanations:**  
- The `tune_unit` might require an intermediate step (e.g., calibration or packaging) not observed in the trajectory.  
- The error could stem from a resource constraint (e.g., insufficient work units) during `tune_unit` execution, though the remaining work units (18) appear sufficient.  

**Applicability:**  
Use this skill when targeting `output:tune_unit` to ensure all listed outputs are completed and verify for unobserved dependencies before invoking the tool.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill:  
**`package_unit` requires `assemble_unit` as a prerequisite.**  

### Observations:  
- The trajectory failed at step 4 when attempting `package_unit` due to a **missing_processing_prerequisite** error.  
- Prior steps completed `calibrate_bench`, `tune_unit`, `form_core`, and reused `treat_core`, `activate_joint`, `shape_joint` (from starting stock).  
- The target output `package_unit` was not achievable because the necessary prerequisites were incomplete.  

### Distinguished Possibilities:  
- **Ruled out**: The `package_unit` tool can be executed without `assemble_unit` (the failure explicitly indicates a missing prerequisite).  
- **Untested**: Alternative missing prerequisites (e.g., `calibrate_bench`, `tune_unit`, or `form_core`), but the error specifically points to a prerequisite gap, not a resource exhaustion or invalid operation.  

### Alternative Explanations:  
- The `assemble_unit` output might be required for `package_unit`, but its absence was not explicitly observed in the trajectory.  
- Other untested dependencies (e.g., `treat_core` or `calibrate_bench`) could also be prerequisites, but the error code suggests a direct missing input rather than a broader workflow issue.  

### Applicability:  
This skill applies to workflows where `package_unit` is a deliverable, requiring `assemble_unit` to be completed first. It does not establish an absolute rule but highlights a critical dependency in this instance.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Packaging-Station Output Production  
**Supported Rules**:  
- The `package_unit` tool requires all outputs in its acceptance rule (not explicitly listed here) to be completed before execution.  
- The `finish_work_order` tool must be used for submission if the target is a local or product order.  
- The `package_unit` step failed due to a **missing_processing_prerequisite**, indicating incomplete dependencies.  

**Observations**:  
- The trajectory completed `activate_joint`, `shape_joint`, `calibrate_bench`, and `assemble_unit` (4 steps), but `package_unit` failed on step 5.  
- Starting stock included `form_core` and `treat_core`, but these were not explicitly required for `package_unit`.  
- The terminal cause explicitly rules out `package_unit` execution without additional prerequisites (e.g., `tune_unit` or unobserved steps).  

**Unresolved Cases**:  
- The exact acceptance rule for `package_unit` (e.g., required outputs) is unspecified.  
- The failure could stem from an untested dependency (e.g., `tune_unit` or calibration steps) or an incomplete sequence.  

**Alternative Explanations**:  
- The `package_unit` tool might require outputs not listed in the starting stock or intermediate steps.  
- The `assemble_unit` output may not satisfy the acceptance rule for `package_unit`, necessitating further processing.  

**Applicability**:  
This skill applies to work orders targeting `output:package_unit` but requires verification of all prerequisites before attempting the tool. The failure in this case highlights the necessity of inspecting `available_outputs` via the `inspect` tool to confirm completeness.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: **Product-orion Acceptance Requires All Specified Outputs**

**Supported Rules:**  
- A product-orion deliverable requires all outputs in its acceptance rule to be completed.  
- The submission tool (`finish_work_order`) must be used only when all required outputs are available.  
- Missing or incomplete processing steps (e.g., `assemble_unit`, `package_unit`, or others) can lead to rejection, even if most steps are completed.  

**Observations:**  
- The trajectory completed 5 out of 6 required outputs (`treat_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, `form_core`) but failed to submit.  
- The terminal cause was `publication_rejected`, indicating the acceptance rule was unmet.  
- The `starting_stock` included the `activate_joint` output, which was not used in the steps.  

**Unresolved Cases:**  
- The missing sixth output could be either `assemble_unit` or `package_unit` (or another unobserved step).  
- The exact acceptance rule for `product-orion` is not explicitly defined in the context, leaving ambiguity about which output was missing.  

**Alternative Explanations:**  
- The rejection might stem from an unlisted dependency (e.g., a hidden rule requiring `activate_joint` to be used).  
- The order might require a different sequence of operations (e.g., `calibrate_bench` before `form_core`).  

**Applicability:**  
This skill applies to instances where a product deliverable requires all listed outputs. It does not establish an "always" rule but highlights the necessity of verifying completeness before submission.
</trajectory_skill>

<trajectory_skill id="R19">


### Skill: Product Acceptance Workflow for `product-orion`  
**Supported Rules**:  
- **Required Outputs**: `product-orion` necessitates all outputs in its acceptance rule, which includes the starting stock (`form_core`, `treat_core`) and additional processed outputs.  
- **Processing Order**: Independent operations can be reordered, but all prerequisites must be completed before submission.  
- **Submission Condition**: `finish_work_order` requires the workpiece to meet the target, which depends on completing all required outputs.  

**Observations**:  
- The trajectory completed **4/5 required outputs** (`activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`) but missed **one critical step** (likely `package_unit` or `tune_unit`).  
- The terminal rejection (`publication_rejected`) confirms the missing output invalidated the submission.  

**Unresolved Cases**:  
- **Untested Possibility**: The missing output could be `package_unit` or `tune_unit`, as neither was executed.  
- **Evidence Rules Out**: Reordering or omitting steps beyond the 4 completed ones (e.g., skipping `package_unit`) directly caused the failure.  

**Preserved Alternatives**:  
- The workflow must ensure all outputs in the acceptance rule are completed before submission.  
- The exact missing step remains undetermined without further data, but the error is tied to incomplete processing.  

**Applicability**: This skill applies to any instance where `product-orion` is the target, requiring all listed outputs to be fulfilled.
</trajectory_skill>

<trajectory_skill id="R20">


### Skill: Packaging as a Required Precondition for Delivery  
**Supported Rules:**  
- **Delivery requires packaging-station output** (`output:package_unit`) as part of the product acceptance rule.  
- **Independent operations** like `calibrate_bench`, `tune_unit`, and `assemble_unit` can be reordered but are not prerequisites for delivery.  
- **Missing packaging** directly causes delivery rejection, as evidenced by the terminal `publication_rejected` outcome despite completing 5/6 required outputs.  

**Observations Establish:**  
- The trajectory failed to call `package_unit`, resulting in its absence from `available_outputs` at delivery.  
- The `deliver` tool’s rejection confirms that packaging is mandatory for delivery acceptance.  

**Unresolved Cases:**  
- **Alternative explanation:** Could the delivery rule require additional outputs (e.g., `treat_core` or `form_core`)? The evidence rules this out, as those outputs were present.  
- **Untested possibility:** Could packaging be optional in other configurations? This instance’s outcome does not generalize to "always" or "never" rules.  

**Applicability:**  
This skill applies to product delivery orders where `package_unit` is explicitly required. Reorder `package_unit` before `deliver` to avoid rejection.
</trajectory_skill>