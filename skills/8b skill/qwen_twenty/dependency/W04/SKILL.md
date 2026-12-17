<trajectory_skill id="R01">


### Provisional Skill: Direct Core Treatment for Treated Core Output  
**Supported Rules**:  
- If the work order requires `output:treat_core` as the sole deliverable, directly using the `treat_core` tool is sufficient, provided no prerequisites are missing.  
- Inspection after treatment confirms the output is available (`available_outputs` includes `output:treat_core`).  
- Submission via `finish_work_order` completes the task when the target output is achieved.  

**Applicability**:  
- Valid for work orders with a target of `output:treat_core` and no additional dependencies (e.g., calibration or assembly).  
- Requires at least 1 work unit and sufficient remaining calls (minimum 2 calls for submission).  

**Unresolved Cases**:  
- **Untested Possibility**: If `treat_core` requires prior steps (e.g., `form_core` or `calibrate_bench`) in other scenarios, this rule may not apply.  
- **Evidence Rules Out**: The trajectory shows no prerequisites for `treat_core` in this case, so assuming dependencies here would be invalid.  

**Preserved Alternatives**:  
- Other work orders may necessitate additional steps (e.g., shaping joints or assembling units) if the target includes multiple outputs.  
- Resource constraints (work units/calls) may require reordering operations for efficiency.  

**Observations**:  
- The single-step `treat_core` succeeded without prior processing, confirming its standalone validity for this target.  
- Inspection post-treatment verified the output, ensuring alignment with the acceptance rule.  
- Submission via `finish_work_order` was correct, as the required output was fulfilled.  

This skill is provisional and applies only to the observed conditions in the trajectory.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Formed Core Production via Treated Core Input  
**Supported Rules**:  
- If the **treated core** output is available in starting_stock, the **form_core** tool can be applied directly to produce the **formed core** output.  
- The **finish_work_order** tool is valid for submission when the **formed core** is the sole required output.  

**Observations**:  
- The trajectory confirms that the **treated core** (starting_stock) enables **form_core** to generate the target **formed core** without intermediate steps.  
- Inspection after **form_core** verifies the output is available, and **finish_work_order** successfully submits the deliverable.  

**Unresolved Cases**:  
- This example does not address scenarios where additional prerequisites (e.g., calibration, assembly) might be required for **form_core**.  
- Alternative paths (e.g., using **shape_joint** or **tune_unit**) are not ruled out but are irrelevant to this specific target.  

**Applicability**:  
Valid for work orders requiring **output:form_core** with **output:treat_core** pre-existing in starting_stock. Does not generalize to all cases.
</trajectory_skill>

<trajectory_skill id="R03">


### Provisional Skill: Activated Joint Production via Direct Activation

**Supported Rules:**  
- **Direct Activation:** The `activate_joint` tool can be used directly to produce the required output `output:activate_joint` without prerequisites.  
- **Submission Requirement:** The `finish_work_order` tool must be used after completing the target output to finalize the work order.  

**Observations Establish:**  
1. The trajectory successfully achieved the target (`output:activate_joint`) by executing `activate_joint` as the third step.  
2. The work order was completed with `finish_work_order` after the target output was available, confirming that the required output met the acceptance rule.  
3. Intermediate steps (`treat_core`, `form_core`) were performed but not required for the target output, as their outputs (`output:treat_core`, `output:form_core`) were not part of the deliverable's acceptance criteria.  

**Untested Possibility vs. Ruled Out:**  
- **Untested Possibility:** Core treatment/forming might be prerequisites for joint activation (e.g., `treat_core` → `form_core` → `activate_joint`).  
- **Evidence Rules Out:** The target output (`output:activate_joint`) was achieved independently of these steps, and the work order succeeded without them. The tool `activate_joint` does not explicitly require inputs, and the starting stock had no prior processed outputs.  

**Alternative Explanations:**  
- The core steps may have been part of a larger process (e.g., a product order requiring multiple outputs), but the current task only required `output:activate_joint`.  
- The model may have executed unnecessary steps due to a misinterpretation of dependencies, but the terminal success confirms the target was valid.  

**Scope:**  
This skill applies to work orders targeting `output:activate_joint` alone. If additional outputs (e.g., `output:treat_core`, `output:form_core`) are required, the core steps would need to be included.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill:  
**Rule**: If the workpiece contains `form_core` and `treat_core` from starting stock, and `activate_joint` and `shape_joint` are completed, then `finish_work_order` can be used to submit the product-solis target.  

**Observations**:  
- The trajectory successfully completed the task by activating and shaping the joint, reusing pre-existing `form_core` and `treat_core` from starting stock.  
- The submission tool `finish_work_order` was valid, indicating the required outputs for product-solis were met.  
- No calls to `assemble_unit` or `tune_unit` were needed, suggesting these steps are not mandatory for this specific product acceptance rule.  

**Untested Possibility**:  
- The product-solis acceptance rule might require additional steps (e.g., `assemble_unit`, `tune_unit`) in other instances, but this evidence does not confirm or deny their necessity.  

**Evidence Rules Out**:  
- Repeating `activate_joint` or `shape_joint` after completion would scrap the workpiece, confirming these steps are single-use and sufficient for this case.  
- The absence of required outputs (e.g., `assemble_unit`) in the trajectory does not invalidate the submission, implying they are not prerequisites for this product-solis target.  

**Alternative Explanations**:  
- The product-solis acceptance rule might vary per instance, and this trajectory reflects a specific configuration where `form_core`, `treat_core`, `activate_joint`, and `shape_joint` suffice.  
- Other workflows involving additional steps could exist but are not ruled out by this example.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Sequential Processing for Product-Luma Assembly  
**Supported Rules:**  
1. **Core Preparation:** `treat_core` → `form_core` must precede joint and assembly steps.  
   - `treat_core` (output: `treat_core`) and `form_core` (output: `form_core`) are prerequisites for subsequent operations.  
2. **Joint Activation and Shaping:** `activate_joint` (output: `activate_joint`) and `shape_joint` (output: `shape_joint`) require prior core and joint treatment.  
3. **Assembly Dependency:** `assemble_unit` (output: `assemble_unit`) depends on all prior outputs (`treat_core`, `form_core`, `activate_joint`, `shape_joint`).  
4. **Final Submission:** `finish_work_order` requires all five outputs (`treat_core`, `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`) to meet the "product-luma" acceptance rule.  

**Observations:**  
- The trajectory confirms that processing steps must be executed in the order: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `finish_work_order`.  
- Each step’s output is reused as input for the next, with no skipped or reordered operations.  
- The submission tool `finish_work_order` is valid only after all five outputs are available.  

**Unresolved Cases:**  
- **Alternative Paths:** The evidence does not rule out the possibility that other tools (e.g., `calibrate_bench`, `package_unit`, `tune_unit`) might be required in different configurations.  
- **Dependency Scope:** While `assemble_unit` is critical here, its necessity for all "product-luma" orders remains untested.  

**Caveats:**  
- This sequence is optimal for the observed case but does not generalize to all instances (e.g., local orders or variants requiring additional steps).  
- The absence of `calibrate_bench` or `package_unit` in the trajectory does not confirm they are unnecessary; it only reflects the specific path taken.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Calibrated Fixture Production via Direct Calibration  
**Supported Rules**:  
- **Direct Calibration Rule**: For a work order requiring `output:calibrate_bench` (calibrated fixture output), the `calibrate_bench` tool can be executed directly without prior processing steps, as no dependencies are required for this output.  
- **Submission Rule**: Once `output:calibrate_bench` is produced, the `finish_work_order` tool is valid for submission, as the target is a local order requiring the named output.  

**Applicability**:  
This rule applies to work orders with a target of `output:calibrate_bench` and starting_stock with no prior operations. It is not generalizable to other outputs (e.g., `form_core` or `assemble_unit`), which may require additional steps.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The evidence does not rule out scenarios where `calibrate_bench` might depend on other tools (e.g., `shape_joint` or `form_core`) in different configurations.  
- **Resource Constraints**: The example uses 1 work unit, but the skill does not account for cases where resource limits (e.g., `work_units` < 1) might prevent execution.  

**Observations**:  
- The trajectory confirms that `calibrate_bench` produces the required output without prerequisites.  
- The use of `finish_work_order` after inspection validates the output, aligning with the local order’s acceptance rule.  
- No other tools were executed, ruling out indirect pathways for this specific target.  

**Caveats**:  
This example does not establish an "always" rule for direct calibration. Other instances may require additional steps, and this skill must be applied cautiously in new contexts.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Direct Tuning with Pre-Existing Calibration  
**Supported Rule:** If the calibrated fixture output (`output:calibrate_bench`) is already present in starting_stock, the tuning-station output (`output:tune_unit`) can be produced directly via the `tune_unit` tool without requiring additional intermediate steps.  

**Observations Establish:**  
- The trajectory confirms that `output:calibrate_bench` was available at the start, allowing the `tune_unit` operation to succeed without needing prior steps like `form_core`, `shape_joint`, or `assemble_unit`.  
- The `tune_unit` tool was applied directly, and the resulting `output:tune_unit` met the work order’s target, leading to successful submission via `finish_work_order`.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested Possibility:** If the calibrated fixture were absent, might additional steps (e.g., calibration or core-forming) be required? This instance does not provide evidence, so it remains an open question.  
- **Ruled Out:** The trajectory explicitly shows no failure or need for retries, confirming that the direct path works under the recorded conditions.  

**Alternative Explanations:**  
- The work order’s acceptance rule might implicitly require other outputs (e.g., `form_core`), but the terminal outcome confirms the target was achieved with only `output:calibrate_bench` and `output:tune_unit`.  
- The `inspect` steps verify that no prerequisites were missing, preserving the validity of the direct approach.  

**Applicability:** Valid only when `output:calibrate_bench` is pre-existing. Not a universal rule.
</trajectory_skill>

<trajectory_skill id="R08">


### Provisional Skill: Product Delivery Workflow  
**Supported Rules:**  
1. **Sequential Processing Dependencies:**  
   - `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`  
   - Each step produces an output required for subsequent operations.  
   - `deliver` requires all intermediate outputs (`assemble_unit`, `package_unit`, etc.) and the pre-existing `treat_core`, `form_core`, and `calibrate_bench` from starting stock.  

2. **Submission Condition:**  
   - Use `deliver` only after completing all required outputs in the correct order.  
   - The `deliver` tool validates the final product against the target "delivered" without additional processing.  

**Observations:**  
- The trajectory confirms that the sequence of operations produces all necessary outputs (5 new required outputs) and meets the delivery target in 6 calls, matching the minimum.  
- The starting stock provided `treat_core`, `form_core`, and `calibrate_bench`, reducing the required steps.  

**Unresolved Cases:**  
- **Alternative Order:** Could `tune_unit` or `package_unit` be reordered without breaking dependencies? The evidence does not test this, so it remains unconfirmed.  
- **Redundancy:** No step appears unnecessary, as each output is explicitly listed in the terminal success.  

**Caveats:**  
- This sequence is optimal for the observed conditions but may not generalize to workflows with different starting stocks or acceptance rules.  
- Reusing pre-existing outputs (e.g., `calibrate_bench`) avoids redundant processing, but reliance on starting stock may vary across instances.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules:**  
1. **Core and Joint Preparation:** `form_core` and `treat_core` (starting stock) are prerequisites.  
2. **Joint Activation and Shaping:** `activate_joint` → `shape_joint` must precede assembly.  
3. **Assembly and Calibration:** `assemble_unit` and `calibrate_bench` are required before tuning.  
4. **Tuning and Packaging:** `tune_unit` → `package_unit` must occur before delivery.  
5. **Final Submission:** `deliver` requires all outputs from steps 1–6.  

**Observations Establish:**  
- The trajectory successfully completed 6 processing steps (excluding starting stock) in sequence, producing outputs: `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`.  
- `deliver` was executed with all required outputs, confirming the acceptance rule for delivery.  

**Untested Possibility:**  
- Could steps like `calibrate_bench` or `tune_unit` be reordered without affecting success? The evidence does not rule this out, as the observed sequence is one valid path.  

**Evidence Rules Out:**  
- Missing steps (e.g., skipping `shape_joint`) would leave incomplete outputs, preventing delivery.  
- Repeating completed operations (e.g., reactivating `activate_joint`) would scrap the workpiece.  

**Alternative Explanations:**  
- Other sequences might satisfy the acceptance rule if they produce the same outputs.  
- The starting stock’s `form_core` and `treat_core` could be substituted with alternative inputs in different contexts.  

This skill applies to instances where the target is delivery and the starting stock includes `form_core` and `treat_core`.
</trajectory_skill>

<trajectory_skill id="R10">


### Skill: Sequential Processing for Product Delivery  
**Supported Rules**:  
- **Dependency Chain**: To deliver a qualified product, the following steps must be executed in sequence:  
  1. **Activate Joint** (`activate_joint`) → Produces `output:activate_joint`.  
  2. **Shape Joint** (`shape_joint`) → Produces `output:shape_joint`.  
  3. **Assemble Unit** (`assemble_unit`) → Produces `output:assemble_unit`.  
  4. **Package Unit** (`package_unit`) → Produces `output:package_unit`.  
  5. **Deliver** (`deliver`) → Requires all outputs from steps 1–4 and starting stock (calibrated fixture, formed core, treated core, tuning-station output).  

**Observations**:  
- The trajectory confirms that these steps are sufficient to meet the delivery acceptance rule, as the final `deliver` action succeeded with `process_score:1.0`.  
- Starting stock provided `calibrate_bench`, `form_core`, `treat_core`, and `tune_unit`, eliminating the need to reprocess them.  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out other valid orderings of independent operations (e.g., tuning or calibration steps).  
- **Tool Redundancy**: The `inspect` tool was unused, but its absence does not invalidate the sequence since the required outputs were already confirmed via observations.  

**Caveats**:  
- This sequence is provisional and applies only to the observed conditions. Other workflows may exist depending on the target's acceptance rules.  
- A single successful trajectory cannot confirm universal applicability; variations in starting stock or target requirements may alter dependencies.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Core Formation Prerequisites  
**Supported Rules**:  
- `form_core` requires **specific unobserved inputs** (e.g., `treat_core`, `shape_joint`, or other unexecuted tools) to succeed.  
- The failure of `form_core` in this instance rules out its execution **without** completing the missing prerequisite(s).  
- The `calibrate_bench` and `tune_unit` outputs, while available, are **insufficient** to satisfy `form_core`'s requirements.  

**Observations**:  
- The trajectory confirms that `form_core` failed due to a **missing_processing_prerequisite**, indicating dependencies not fulfilled by the starting stock or prior steps.  
- The `tune_unit` output was completed, but it does not substitute for the prerequisite(s) required by `form_core`.  
- The starting stock included `calibrate_bench`, but this alone is **not sufficient** to trigger `form_core` successfully.  

**Unresolved Cases**:  
- The exact prerequisite(s) for `form_core` remain **unidentified** (e.g., could be `treat_core`, `shape_joint`, or another tool).  
- Alternative explanations (e.g., resource constraints, sequence dependencies) are **not ruled out** by this single example.  

**Applicability**:  
This skill applies to any instance where `form_core` is attempted without confirming its required inputs. It emphasizes the need to **verify prerequisite completion** before invoking `form_core`, while preserving ambiguity about the specific missing steps.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Joint Activation Prerequisite  
**Supported Rule**: To produce `output:activate_joint`, the `shape_joint` operation must be completed first.  
**Applicability**: This rule applies when `activate_joint` fails due to missing prerequisites, as observed in the trajectory.  
**Observed Evidence**:  
- `activate_joint` failed with `missing_processing_prerequisite` after `treat_core` and `tune_unit` were completed but `shape_joint` was not executed.  
- Starting stock included `calibrate_bench` (already present), but no other pre-processing steps (e.g., `shape_joint`) were performed.  
**Unresolved Cases**:  
- Could other steps (e.g., `form_core` or `assemble_unit`) also be prerequisites? The evidence does not confirm or deny this.  
- Is `shape_joint` the only missing prerequisite, or are multiple steps required? The terminal cause only specifies a missing prerequisite, not its identity.  
**Alternative Explanations**:  
- The failure might stem from unobserved dependencies (e.g., resource constraints) rather than the absence of `shape_joint`.  
- The `activate_joint` tool might require additional inputs not listed in the tool description.  

This skill highlights a tested dependency (`shape_joint → activate_joint`) while preserving unresolved possibilities.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: `shape_joint_requires_activate_joint`  
**Supported Rules**:  
- To produce `output:shape_joint`, the `activate_joint` operation must be completed first.  
- The `shape_joint` tool requires the `output:activate_joint` as a prerequisite.  

**Observations**:  
- The trajectory failed at step 5 when attempting `shape_joint`, citing a `missing_processing_prerequisite`.  
- Prior steps included `treat_core`, `calibrate_bench`, `tune_unit`, and `form_core`, but not `activate_joint`.  
- The `shape_joint` tool’s failure aligns with the hypothesis that `activate_joint` is a required input.  

**Unresolved Cases**:  
- The evidence does not explicitly state the prerequisites for `shape_joint`, so this inference is untested.  
- Alternative explanations (e.g., needing `form_core` or `calibrate_bench` directly) are not ruled out by the data.  

**Applicability**:  
- This rule applies only if `activate_joint` is confirmed as a prerequisite in the instance’s fixed rules.  
- Independent operations like `treat_core` or `calibrate_bench` may still be valid but are not required for this specific skill.  

**Caveats**:  
- A single failure does not confirm an "always" rule; further testing is needed.  
- The `shape_joint` tool might have other undetected prerequisites.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Assembly-Station Output Dependency

**Supported Rules:**  
- **Required Inputs for `assemble_unit`:** The `assemble_unit` tool requires the outputs `form_core`, `treat_core`, and `calibrate_bench` to be completed before execution. These are inferred from the trajectory's failure at step 6, where the candidate was voided due to a missing prerequisite despite these steps being completed earlier.  
- **Independent Operations:** Steps like `tune_unit`, `activate_joint`, and `package_unit` are not prerequisites for `assemble_unit` in this context, as they were executed but did not resolve the failure.  

**Observations:**  
- The trajectory failed at step 6 when attempting `assemble_unit`, indicating a missing prerequisite even after completing `form_core`, `treat_core`, and `calibrate_bench`.  
- The `assemble_unit` tool’s acceptance rule likely requires all three of these outputs, but the failure suggests an untested dependency (e.g., a specific order or additional input).  

**Unresolved Cases:**  
- **Untested Possibility:** The `assemble_unit` might require an additional output not yet identified (e.g., `shape_joint` or `tune_unit`).  
- **Evidence Rules Out:** The completion of `form_core`, `treat_core`, and `calibrate_bench` alone is insufficient, implying a missing or misordered dependency.  

**Preserved Alternatives:**  
- The failure could stem from an unobserved prerequisite (e.g., a resource constraint or a hidden rule in the acceptance criteria).  
- The order of operations might matter, as the `assemble_unit` could depend on intermediate steps not explicitly listed in the tool’s description.  

**Action Guidance:**  
Before attempting `assemble_unit`, verify the completion of `form_core`, `treat_core`, and `calibrate_bench`, and ensure no other hidden prerequisites are unmet. Reorder or add steps as needed, but avoid redundant processing to conserve work units.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: Tuning-Station Output Dependency  
**Supported Rules:**  
- To produce `output:tune_unit`, the workpiece must have `output:assemble_unit` and `output:treat_core` available. These are inferred from the trajectory's failure at step 5, where `tune_unit` was attempted despite prior completion of `assemble_unit` (step 4) and the presence of `treat_core` in starting stock.  
- The failure at step 5 (`terminal_cause: missing_processing_prerequisite`) rules out the possibility that `tune_unit` could be executed without these prerequisites.  

**Applicability:**  
This rule applies to work orders targeting `output:tune_unit` where `assemble_unit` and `treat_core` are required inputs. It assumes that other steps (e.g., `form_core`, `shape_joint`, `activate_joint`) are already fulfilled, as observed in the trajectory.  

**Unresolved Cases:**  
- The trajectory does not specify whether additional prerequisites (e.g., `calibrate_bench`, `package_unit`) are required for `tune_unit`. These remain untested possibilities.  
- The failure could also stem from unobserved dependencies (e.g., resource constraints or order-specific rules not documented in the context).  

**Preserved Alternatives:**  
- The failure might be due to an unlisted prerequisite (e.g., `calibrate_bench` or `package_unit`).  
- The `tune_unit` tool might require all outputs from prior steps (`form_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `treat_core`), but this is not definitively confirmed.  

**Observation Summary:**  
The trajectory demonstrates that `tune_unit` cannot be executed without `assemble_unit` and `treat_core`, but the exact full dependency list for `tune_unit` remains unresolved.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: **Assembly-Unit Prerequisite for Packaging**

#### **Supported Rules**  
- **Rule 1:** The `package_unit` tool requires the `assemble_unit` output as a prerequisite.  
- **Rule 2:** Completion of `assemble_unit` must occur before attempting `package_unit`.  

#### **Observations**  
1. **Failure Cause:** The `package_unit` step failed with a `missing_processing_prerequisite` error, indicating an unmet requirement.  
2. **Available Outputs at Failure:** `output:activate_joint`, `calibrate_bench`, `form_core`, `shape_joint`, `treat_core`, `tune_unit` were present.  
3. **Missing Output:** `assemble_unit` was not completed, as it was not listed in available outputs at step 4.  

#### **Distinguished Cases**  
- **Tested Possibility:** The failure was directly tied to the absence of `assemble_unit`, confirmed by the terminal cause.  
- **Eliminated Possibilities:**  
  - `calibrate_bench` was completed (already in available outputs).  
  - Other steps (e.g., `tune_unit`, `shape_joint`) were completed but unrelated to `package_unit`'s prerequisites.  

#### **Unresolved Cases**  
- **Alternative Explanation:** Could `package_unit` require additional outputs (e.g., `tune_unit` or `shape_joint`)? The evidence does not confirm this, as those outputs were present but the error persisted.  
- **Scope Limitation:** The skill applies to this instance only; other workflows may have different dependencies.  

#### **Applicability**  
- **Valid For:** Work orders targeting `output:package_unit` where `assemble_unit` is not pre-supplied.  
- **Invalid For:** Work orders where `assemble_unit` is already completed or bypassed via alternative rules.  

This skill highlights the necessity of verifying prerequisite outputs before initiating downstream processes, ensuring alignment with the fixed acceptance rules.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Packaging Requires Tuning  
**Supported Rules**:  
- **Prerequisite Rule**: The `package_unit` operation requires the `tune_unit` output as an input (untested possibility).  
- **Observation**: The failed attempt to execute `package_unit` (step 5) was explicitly invalidated by the system with a `missing_processing_prerequisite` terminal cause. This rules out the possibility that `package_unit` could be completed without `tune_unit`.  

**Applicability**:  
- This rule applies to any work order targeting `output:package_unit` where `tune_unit` has not been completed.  
- Independent operations like `calibrate_bench` or `assemble_unit` can be reordered, but `tune_unit` must precede `package_unit` if the target is `output:package_unit`.  

**Unresolved Cases**:  
- The absence of explicit input dependencies in the tool descriptions leaves alternative explanations (e.g., `assemble_unit` or `form_core` as prerequisites) untested.  
- The failure could also stem from unobserved resource constraints (e.g., work units) or unlisted input requirements for `package_unit`.  

**Citation**:  
- Step 5’s failure (`candidate_voided: true`) directly links the missing prerequisite to the inability to complete `package_unit`.  
- The `available_outputs` prior to step 5 did not include `tune_unit`, confirming its absence as the critical factor.
</trajectory_skill>

<trajectory_skill id="R18">


### Provisional Skill: Core and Joint Preparation for Product-Solis  
**Supported Rules:**  
1. **Core Treatment and Formation:** `treat_core` and `form_core` are prerequisites for core-related outputs, which are likely part of the product-solis acceptance rule.  
2. **Joint Activation and Tuning:** `activate_joint` and `tune_unit` are required to produce joint and unit-related outputs, which are necessary for assembly.  
3. **Calibration Dependency:** The pre-existing `calibrate_bench` output from starting stock is a foundational input for subsequent steps.  

**Observations Establish:**  
- The trajectory completed `treat_core`, `form_core`, `tune_unit`, and `activate_joint`, but failed to execute `assemble_unit` and `package_unit`.  
- The submission via `finish_work_order` was rejected, indicating missing outputs or incomplete processing for product-solis.  
- The `calibrate_bench` output was already present, aligning with the starting stock, but no further calibration steps were observed.  

**Untested Possibility vs. Rules Out:**  
- **Untested:** The failure might stem from missing `assemble_unit` or `package_unit` steps, which are not explicitly ruled out by the evidence.  
- **Rules Out:** The sequence of core/joint processing (steps 1–4) was sufficient to meet partial requirements, but the rejection confirms additional steps (e.g., assembly, packaging) or quality checks are mandatory.  

**Alternative Explanations:**  
- The rejection could arise from unobserved dependencies (e.g., resource constraints, order-specific rules).  
- The `finish_work_order` tool might require explicit validation of all outputs in the product-solis acceptance rule, which includes steps beyond the executed ones.  

**Applicability:** This skill applies to workflows requiring core and joint preparation but does not guarantee success without verifying full acceptance criteria.
</trajectory_skill>

<trajectory_skill id="R19">


### Provisional Skill: Core and Joint Processing Sequence for Product-Luma  
**Supported Rules:**  
1. **Core Preparation:** `treat_core` → `form_core` (treatment precedes forming).  
2. **Joint Activation:** `shape_joint` → `activate_joint` (shaping precedes activation).  
3. **Tuning:** `tune_unit` must be performed after core and joint steps.  
4. **Assembly and Packaging:** `assemble_unit` and `package_unit` are required for product-luma acceptance.  

**Applicability:**  
- Observed in trajectory R19: `treat_core`, `form_core`, `shape_joint`, `activate_joint`, `tune_unit` were completed, but `assemble_unit` and `package_unit` were missing.  
- Submission via `finish_work_order` failed due to incomplete outputs (terminal cause: "publication_rejected").  

**Unresolved Cases:**  
- **Untested Possibility:** Could `assemble_unit` or `package_unit` be optional in some configurations?  
- **Evidence Rules Out:** The rejection in R19 confirms that both `assemble_unit` and `package_unit` are required for product-luma acceptance. A single trajectory cannot establish an "always" rule, but this case rules out omitting these steps.  

**Preserved Alternatives:**  
- If `assemble_unit` or `package_unit` are not performed, the product-luma may still meet local criteria (e.g., via `deliver`), but the terminal outcome here explicitly rejects publication.  
- Independent operations (e.g., `calibrate_bench`) are already satisfied via starting stock.  

**Key Observation:**  
The sequence `treat_core` → `form_core` → `shape_joint` → `activate_joint` → `tune_unit` is necessary but insufficient. Final steps `assemble_unit` and `package_unit` are critical for product-luma acceptance.
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: **Product Delivery Requires Packaging**

#### **Supported Rules and Applicability**
- **Rule**: A product delivery order requires all outputs in its acceptance rule, including the packaging-station output (`output:package_unit`).  
- **Applicability**: This rule applies when the target is "delivered" and the submission tool is `deliver`. The trajectory demonstrates that omitting `package_unit` resulted in a rejected delivery.  
- **Dependencies**: Packaging must precede delivery, as the `deliver` tool failed when `package_unit` was not completed.  

#### **Observed Evidence**
- **Confirmed**: The trajectory completed `treat_core`, `form_core`, `activate_joint`, `shape_joint`, `tune_unit`, and `assemble_unit` but skipped `package_unit`.  
- **Rejected Delivery**: The `deliver` step was attempted with incomplete outputs (missing `package_unit`), leading to a `publication_rejected` terminal cause.  
- **Starting Stock**: The `calibrate_bench` output was pre-existing, but it was not required for the final delivery step.  

#### **Untested Possibilities**
1. **Alternative Outputs**: Could other tools (e.g., `tune_unit` or `assemble_unit`) implicitly satisfy packaging requirements? The evidence rules this out, as the delivery failed explicitly.  
2. **Order of Operations**: Could `package_unit` have been executed after `deliver`? The trajectory’s failure suggests packaging must precede delivery.  

#### **Unresolved Cases**
- **Ambiguity in Acceptance Rules**: The exact acceptance criteria for "delivered" are not explicitly defined, but the failure implies `package_unit` is mandatory.  
- **Resource Constraints**: The work order had sufficient work units (18 remaining) and calls (25) to complete `package_unit`, but it was not executed.  

#### **Conclusion**
The trajectory establishes that **packaging is a prerequisite for delivery**. While the evidence rules out delivery without packaging, other untested dependencies (e.g., calibration or tuning) might also be required. This skill prioritizes `package_unit` before `deliver` for future tasks.
</trajectory_skill>