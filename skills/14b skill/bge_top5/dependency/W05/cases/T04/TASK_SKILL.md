<trajectory_skill id="R04">


### Provisional Skill: Shape Joint Output from Activated Joint

**Supported Rules:**  
- When the `output:activate_joint` is present in starting stock, the `shape_joint` tool produces the required `output:shape_joint` directly.  
- Inspection confirms availability of `output:shape_joint` after successful execution of `shape_joint`.  
- Submission via `finish_work_order` is valid once the target output is available.  

**Applicability:**  
This sequence applies when the target is `output:shape_joint` and `output:activate_joint` is already present in starting stock. No intermediate steps (e.g., calibration, core treatment) are required for this specific goal.  

**Unresolved Cases:**  
- Whether other operations (e.g., `calibrate_bench`, `treat_core`) could interfere or be prerequisites in different configurations (not tested here).  
- Whether `shape_joint` depends on unmentioned prerequisites (not ruled out by this evidence).  

**Observed Steps:**  
1. `inspect` confirmed `output:activate_joint` was available.  
2. `shape_joint` was executed, producing `output:shape_joint`.  
3. `inspect` verified completion of `shape_joint`.  
4. `finish_work_order` submitted the target successfully.  

**Evidence Rules Out:**  
- Unnecessary processing like `calibrate_bench` or `tune_unit` for this specific task.  

**Alternative Explanations Preserved:**  
- The trajectory does not confirm whether `shape_joint` could fail or require additional inputs in other scenarios.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules & Applicability**  
- **Required Sequence**: To produce `output:assemble_unit`, the steps `treat_core` → `form_core` → `shape_joint` → `assemble_unit` must be executed in this order, assuming the starting stock already includes `output:activate_joint`.  
- **Inputs Inferred**: The `assemble_unit` operation depends on prior completion of `treat_core`, `form_core`, and `shape_joint`, as these outputs were available when `assemble_unit` was executed in this trajectory.  
- **Submission**: Use `finish_work_order` once `output:assemble_unit` is available, as confirmed by the terminal success in this case.  

**Unresolved Cases & Alternatives**  
- **Untested Possibilities**:  
  - Could `treat_core` and `form_core` be reordered?  
  - Might `shape_joint` be skipped if `output:activate_joint` is already present?  
  - Are other outputs (e.g., `calibrate_bench`, `package_unit`) ever required for `assemble_unit`?  
- **Evidence-Ruled-Out**:  
  - Repeating a completed operation (e.g., re-running `treat_core`) would scrap the workpiece, as observed in the instructions.  
  - Submitting before `output:assemble_unit` is available (e.g., at step 3) would fail, as the terminal outcome confirms success only after step 4.  

**Preservation of Alternatives**  
This trajectory does not confirm that the inferred sequence is universally required. Other dependencies or shortcuts may exist in different contexts, but they are not contradicted by this instance.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Tuning-Station Output Production

**Supported Rules:**  
To produce the **tuning-station output** (`output:tune_unit`), the trajectory confirms that the following operations were executed in sequence:  
1. **`shape_joint`** (producing `output:shape_joint`)  
2. **`assemble_unit`** (producing `output:assemble_unit`)  
3. **`calibrate_bench`** (producing `output:calibrate_bench`)  
4. **`tune_unit`** (producing `output:tune_unit`)  

These steps were necessary in this instance, as the starting stock did not include the required intermediate outputs (`output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`), even though some core outputs (`output:activate_joint`, `output:form_core`, `output:treat_core`) were pre-supplied.  

**Applicability:**  
- The **`tune_unit`** tool requires all its prerequisites (as inferred from the sequence of operations and the need to generate intermediate outputs).  
- The **`finish_work_order`** tool was used to submit the final product, confirming that the target (`output:tune_unit`) met acceptance rules.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative sequences (e.g., reordering `assemble_unit` and `calibrate_bench`) or omitted steps (if dependencies are not strictly enforced) might also succeed.  
- **Evidence-Ruled-Out Cases:** Reusing incomplete or missing prerequisites (e.g., skipping `shape_joint`) would fail, as the trajectory shows that all intermediate outputs were explicitly generated.  

**Observations:**  
- The **starting_stock** included `output:activate_joint`, `output:form_core`, and `output:treat_core`, but not the intermediate outputs required for `tune_unit`.  
- The **work_units** decreased by 4 (from 24 to 20), matching the 4 processing steps executed.  
- The **submission** via `finish_work_order` succeeded, confirming that the target output was valid.  

**Preserved Alternative Explanations:**  
- The acceptance rules for `output:tune_unit` may implicitly require the intermediate outputs (`shape_joint`, `assemble_unit`, `calibrate_bench`), but this cannot be confirmed without further evidence.  
- The observed sequence may reflect tool-specific dependencies not explicitly stated in the instructions.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: **Activate Joint Before Shaping**

**Supported Rules:**  
- To produce the `output:shape_joint`, the `activate_joint` operation must be completed before `shape_joint` is executed.  
- The `shape_joint` tool requires the `output:activate_joint` as a prerequisite, which was missing in the failed trajectory (R12).  

**Applicability:**  
- This rule applies when the target is `output:shape_joint` and the starting stock includes `output:treat_core` (as in R12).  
- The `calibrate_bench` and `form_core` steps are not prerequisites for `shape_joint` but may be required for other deliverables.  

**Unresolved Cases:**  
- Alternative dependencies (e.g., `assemble_unit` or `tune_unit`) are untested and could potentially be prerequisites for `shape_joint` in other configurations.  
- The evidence rules out the possibility of skipping `activate_joint`, but does not confirm whether `calibrate_bench` or `treat_core` are strictly required for `shape_joint`.  

**Observations from R12:**  
- Attempting `shape_joint` without `activate_joint` caused irreversible failure (`candidate_void`).  
- `form_core` and `calibrate_bench` were completed but did not satisfy the missing prerequisite for `shape_joint`.  

**Preserved Explanations:**  
- The failure in R12 establishes that `activate_joint` is necessary for `shape_joint`, but does not confirm whether other steps (e.g., `assemble_unit`) are also required.  
- A single example cannot establish an "always" rule; further testing is needed to validate dependencies in other contexts.
</trajectory_skill>

<trajectory_skill id="R14">


### Provisional Skill: Assembly-Station Prerequisite Dependency

**Observed Rule**:  
To produce `output:assemble_unit`, the `shape_joint` output (not `activate_joint`) must be completed before assembly. The trajectory shows that attempting `assemble_unit` after `activate_joint` failed due to a "missing_processing_prerequisite," implying the assembly station requires the *shaped* joint (not activated) as an input.

**Applicability**:  
- **Required Inputs**: Based on the failure, `assemble_unit` likely depends on `output:shape_joint` (not `output:activate_joint`) and possibly other preprocessed components (e.g., `treat_core`, `calibrate_bench`).  
- **Execution Order**: `shape_joint` must precede `assemble_unit`, and `calibrate_bench` may be a prerequisite for other steps but not directly for assembly.  

**Unresolved Cases**:  
- The exact input requirements for `assemble_unit` are not explicitly documented in the tool definitions. While the trajectory rules out `activate_joint` as a valid input, alternative explanations (e.g., missing `treat_core`, insufficient work units) cannot be definitively excluded without further evidence.  
- The role of `form_core` in the assembly process remains unclear, as it was present in the starting stock but not explicitly used in the failed attempt.  

**Preserved Alternatives**:  
- The failure could stem from a missing dependency beyond `shape_joint` (e.g., an uncalibrated fixture or incomplete core treatment).  
- Reordering operations (e.g., calibrating the bench after shaping the joint) might resolve the issue if the calibration is a prerequisite for assembly.  

**Actionable Insight**:  
Prioritize completing `shape_joint` before attempting `assemble_unit`, and verify all required inputs via inspection to avoid irreversible failures.
</trajectory_skill>