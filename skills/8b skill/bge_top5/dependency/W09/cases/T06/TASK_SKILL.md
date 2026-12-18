<trajectory_skill id="R01">


### Provisional Skill: Direct Treated Core Production  
**Supported Rule**: If the target output is `output:treat_core` and no prior processing steps are required (as indicated by `starting_stock` and inspection), directly use the `treat_core` tool to fulfill the work order.  
**Applicability**: Valid when the required output is explicitly `output:treat_core` and no intermediate steps (e.g., forming, shaping, or assembling) are mandated by the acceptance rule.  
**Observed Validity**: The trajectory confirms that applying `treat_core` alone suffices for this instance, as it produces the required output without needing additional operations.  
**Unresolved Cases**: If the target required dependencies (e.g., `form_core` or `shape_joint`), this approach would fail. The evidence does not rule out scenarios where upstream processing is necessary for other targets.  
**Caveat**: This rule is instance-specific; other work orders may require additional steps even if the target is `output:treat_core`. Always inspect to confirm prerequisites.  

**Evidence Summary**:  
- Step 2 directly applied `treat_core`, producing the required output.  
- Subsequent inspection confirmed `output:treat_core` was available.  
- Submission via `finish_work_order` completed the task without errors.  
- No prior operations (e.g., calibration, assembly) were needed for this target.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core Directly from Treated Core  
**Supported Rules:**  
- If the **treated_core** is present in starting_stock, the **form_core** tool can be used to produce **output:form_core** without requiring additional preprocessing steps (e.g., calibrate_bench, shape_joint, or activate_joint).  
- The **finish_work_order** tool is sufficient for submission when **output:form_core** is the target deliverable, as it aligns with the acceptance rule for product orders.  

**Observations Establish:**  
- The trajectory confirms that **form_core** succeeded when **treated_core** was already available, producing **output:form_core** and completing the work order with **finish_work_order**.  
- Inspection steps validated the presence of **output:form_core** and **output:treat_core** post-processing, confirming the dependency chain.  

**Untested Possibilities:**  
- The skill assumes **treated_core** is always a prerequisite for **form_core**. If **treated_core** were absent, alternative steps (e.g., treat_core) might be required, but this case does not explore such scenarios.  
- The use of **finish_work_order** instead of **deliver** may depend on whether the target is a local order or a product delivery, but the evidence does not clarify this distinction.  

**Resolved Cases:**  
- The trajectory rules out the need for intermediate steps (e.g., calibrate_bench, assemble_unit) when the target is solely **output:form_core**.  
- Reusing **output:treat_core** from starting_stock avoids redundant processing, aligning with the "reuse supplied outputs" instruction.  

**Alternative Explanations:**  
- If the work order required additional outputs (e.g., packaging or tuning), further steps might be necessary. However, the terminal outcome confirms the task succeeded with only **form_core** and **finish_work_order**.  
- The absence of work unit exhaustion or irreversible failures suggests the process was optimal for the given conditions.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Core Formation and Assembly for Product-Luma  
**Supported Rules:**  
1. **Core Formation Requirement:** `form_core` must be executed before `assemble_unit` to produce the necessary `output:form_core` for assembly.  
2. **Inspection Dependency:** An inspection (`inspect`) is required after `form_core` to confirm its completion and validate the workpiece state.  
3. **Submission via `finish_work_order`:** Once `assemble_unit` is completed, the product can be submitted using `finish_work_order` for acceptance.  

**Applicability:**  
- This sequence applies to product-luma targets requiring a formed core and assembly.  
- The `treat_core` output (previously in starting stock) is not used here, indicating it may be irrelevant to this specific deliverable or optional in other contexts.  

**Unresolved Cases:**  
- **Treat_core Role:** The presence of `treat_core` in starting stock is untested for this task. It may or may not be required for other product variants.  
- **Optimal Efficiency:** The trajectory used 4 calls (including inspection) instead of the minimum 3, suggesting potential redundancies (e.g., inspection after `form_core` could be skipped if dependencies are strictly enforced).  

**Evidence-Ruled Out:**  
- `treat_core` is not required for this product-luma target, as it was not used in the successful trajectory.  
- Reordering `form_core` and `assemble_unit` would fail due to missing prerequisites.  

**Alternative Explanations:**  
- The `treat_core` might be a prerequisite for other product types but not for product-luma.  
- Inspection after `form_core` could be a safeguard for error detection, though not strictly necessary for completion.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Form Core Requires Treat Core as a Prerequisite  
**Supported Rules**:  
- The `form_core` tool requires the `treat_core` output as an input, based on the observed failure in the trajectory.  
- The failure of `form_core` (step 4) with a "missing_processing_prerequisite" error suggests that `treat_core` was not completed before attempting `form_core`.  

**Applicability**:  
- This rule applies to work orders targeting `output:form_core` where `treat_core` is not explicitly listed as a prerequisite in the starting stock or prior steps.  
- The observed failure rules out the possibility of completing `form_core` without `treat_core` in this instance.  

**Unresolved Cases**:  
- Alternative explanations for the failure include missing dependencies like `calibrate_bench` or `shape_joint`, but the trajectory confirms these were available.  
- The rule does not establish a universal dependency (e.g., `form_core` might require `treat_core` in some contexts but not others).  

**Observations**:  
- The trajectory completed `shape_joint`, `calibrate_bench`, and `form_core`, but `form_core` failed due to a missing prerequisite.  
- The starting stock included `activate_joint`, but `treat_core` was not performed.  

**Citations**:  
- Step 4 failure: `"terminal_cause":"missing_processing_prerequisite"`  
- Available outputs after step 3: `["output:activate_joint", "output:calibrate_bench", "output:shape_joint"]` (no `treat_core`).
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Tuning-Station Output Dependency  
**Supported Rules**:  
- To produce `output:tune_unit`, the workpiece must have **`output:assemble_unit`**, **`output:shape_joint`**, and **`output:form_core`** as prerequisites.  
- The **`tune_unit`** tool requires all outputs from prior steps in the assembly chain (core-forming, joint-shaping, and unit-assembly) to be completed.  

**Applicability**:  
- Valid for work orders targeting `output:tune_unit` where the starting stock includes `output:treat_core` and `output:activate_joint`.  
- Requires the sequence: `form_core` → `assemble_unit` → `shape_joint` → `tune_unit`.  

**Unresolved Cases**:  
- The failure in this instance suggests an **untested possibility**: `tune_unit` may require an additional input (e.g., `calibrate_bench` or `package_unit`), not observed in this trajectory.  
- The evidence **rules out** missing inputs from the starting stock (e.g., `treat_core` and `activate_joint` were present).  

**Alternative Explanations**:  
- The failure could stem from a **missing intermediate step** (e.g., calibration or packaging) required by `tune_unit`, even if not explicitly stated in tool descriptions.  
- A **work-unit constraint** might have been exceeded, though the terminal log shows `work_units_spent` = 4 (within the initial 24).  

**Observations**:  
- Steps 1–3 successfully produced `form_core`, `assemble_unit`, and `shape_joint`.  
- Step 4 failed with `terminal_cause`: "missing_processing_prerequisite", implying a dependency not met despite available outputs.  
- No tool descriptions specify input requirements, so dependencies are inferred from success/failure patterns.  

This skill is **not sufficient for an "always" rule** but provides a baseline for future tasks.
</trajectory_skill>