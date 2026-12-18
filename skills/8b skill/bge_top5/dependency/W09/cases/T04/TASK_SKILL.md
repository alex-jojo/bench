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

<trajectory_skill id="R07">


### Provisional Skill: Tuning-Station Output Production  
**Supported Rules**:  
- **Required Outputs**: To complete a product or delivery order targeting `output:tune_unit`, the following steps must be executed in sequence:  
  1. `activate_joint` (produces `output:activate_joint`).  
  2. `shape_joint` (produces `output:shape_joint`).  
  3. `calibrate_bench` (produces `output:calibrate_bench`).  
  4. `tune_unit` (produces `output:tune_unit`).  
- **Prerequisites**: The starting stock includes `output:form_core`, `output:assemble_unit`, and `output:treat_core`, which are reusable but not explicitly required for the tuning-station output.  
- **Submission**: Use `finish_work_order` after all required outputs are available.  

**Observations**:  
- The trajectory successfully completes the task in 5 calls, with all intermediate outputs (`activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`) added to `available_outputs` sequentially.  
- The `tune_unit` step depends on prior calibration (`calibrate_bench`) and joint preparation (`activate_joint`, `shape_joint`).  

**Unresolved Cases**:  
- **Alternative Path**: Could `calibrate_bench` be omitted if the tuning station already assumes a calibrated fixture? The evidence does not rule this out, as the trajectory includes calibration.  
- **Redundancy**: The starting stock includes `output:form_core` and `output:treat_core`, but their role in the tuning process remains untested. They may be prerequisites for other steps not explicitly documented here.  

**Key Distinction**:  
- The evidence **rules out** skipping `calibrate_bench` or `shape_joint` for the tuning-station output, as their absence would leave critical dependencies unmet.  
- The sequence **does not establish** that these steps are universally required for all tuning tasks, as this example may involve specific constraints.  

This skill applies to work orders requiring `output:tune_unit` and assumes the listed dependencies are valid for the instance.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules**:  
- **Core Preparation**: `treat_core` → `form_core` (treated core is a prerequisite for forming the core).  
- **Assembly Dependency**: `assemble_unit` requires `output:activate_joint` (supplied) and `output:shape_joint` (supplied) as inputs.  
- **Calibration Timing**: `calibrate_bench` must precede `assemble_unit` to ensure alignment.  
- **Final Packaging**: `package_unit` is required before `deliver` to meet delivery acceptance criteria.  

**Observations Established**:  
- The trajectory confirms that `treat_core` and `form_core` are executed in sequence, with `treat_core` producing a prerequisite for `form_core`.  
- `calibrate_bench` is performed before `assemble_unit`, aligning with the need for calibration prior to assembly.  
- All required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are generated in the observed order, culminating in `deliver`.  

**Untested Possibilities**:  
- Could `tune_unit` be reordered before `calibrate_bench`? The evidence does not rule this out, but the observed sequence prioritizes calibration for assembly.  
- Could `package_unit` be omitted? The terminal success requires it for delivery, so its absence would fail acceptance.  

**Reservations**:  
- The starting stock provides `output:activate_joint` and `output:shape_joint`, but their use in `assemble_unit` assumes no additional dependencies.  
- The skill assumes the observed sequence is optimal, but alternative orders (e.g., tuning before calibration) might also work if resources permit.  

**Applicability**: Valid for work orders with identical starting_stock and delivery requirements. Not universally applicable to all configurations.
</trajectory_skill>

<trajectory_skill id="R15">


### Provisional Skill: **Tune Unit Requires Assemble Unit**
**Supported Rules:**  
- To produce `output:tune_unit`, the `assemble_unit` output must be completed first.  
- The `assemble_unit` operation is a prerequisite for `tune_unit` in this instance.  

**Observations:**  
- The trajectory failed at step 6 when attempting `tune_unit` due to a `missing_processing_prerequisite`.  
- Prior steps completed `treat_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, and `form_core`, but `assemble_unit` was not executed.  
- The target `output:tune_unit` requires all outputs in its acceptance rule, which may implicitly include `assemble_unit`.  

**Untested Possibility:**  
- `assemble_unit` might not be universally required for `tune_unit` in all cases, but this instance’s failure rules out its omission.  

**Alternative Explanations:**  
- The `tune_unit` step could depend on other unobserved outputs (e.g., `package_unit`), but the evidence prioritizes `assemble_unit` as the missing prerequisite.  
- The `tune_unit` tool’s acceptance rule may include additional constraints not explicitly listed in the tool’s description.  

**Applicability:**  
- This rule applies to this specific work order and its target (`output:tune_unit`).  
- Independent operations (e.g., `calibrate_bench`, `form_core`) can be reordered, but `assemble_unit` must precede `tune_unit` here.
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