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