<trajectory_skill id="R01">


### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rule**:  
When the target is `output:treat_core` and the starting stock contains no prior processing (as indicated by empty `available_outputs` and `episode_completed_operations`), the `treat_core` operation alone suffices to meet the deliverable. This is confirmed by the trajectory where `treat_core` was executed directly, producing the required output without intermediate steps like `form_core`.

**Applicability**:  
This rule applies to scenarios where the workpiece is in its raw state (no prior processing) and the goal is solely the treated core. The example demonstrates that no calibration, assembly, or tuning steps are required for this specific target.

**Unresolved Cases**:  
- **Untested Possibility**: Whether `form_core` is a prerequisite for `treat_core` in other contexts (e.g., if starting stock requires shaping or forming first). The evidence here does not rule this out, as the trajectory did not attempt `form_core`.  
- **Evidence-Ruled-Out Case**: Repeating `treat_core` after scrapping the workpiece (e.g., due to failed prior steps) is invalid, as per the instruction that repeating a completed operation scraps the workpiece.  

**Alternative Explanations**:  
The trajectory does not confirm whether `form_core` could also be used to achieve `output:treat_core` (e.g., via a different processing chain). This remains an open possibility unless explicitly tested.  

**Preserved Dependencies**:  
- `inspect` is required to confirm available outputs and completed operations before submission.  
- `finish_work_order` is the correct submission tool for local targets like `output:treat_core`.  

This skill emphasizes minimal steps for raw-to-treated-core workflows but avoids generalizing beyond the observed conditions.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules & Observations**  
- To produce `output:assemble_unit`, the trajectory confirms that **`treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`** is a viable sequence.  
- All prior outputs (`output:treat_core`, `output:form_core`, `output:activate_joint`, `output:shape_joint`) were available before `assemble_unit` was executed, suggesting they may be prerequisites (though tool descriptions do not explicitly define inputs).  
- The work order succeeded with **no irreversible failures**, confirming this sequence meets the target acceptance rule for `output:assemble_unit`.  

**Untested Possibilities**  
- Alternative orders of independent operations (e.g., `calibrate_bench` or `tune_unit`) are not ruled out, as their relevance to this target was untested.  
- The necessity of all four prior steps (`treat_core`, `form_core`, `activate_joint`, `shape_joint`) is inferred from this single example but not proven to be minimal or exclusive.  

**Unresolved Cases**  
- Tool input dependencies are not explicitly defined in the provided context, so alternative paths (e.g., skipping steps) remain plausible but unverified.  
- The role of `inspect` or resource constraints (e.g., `work_units`) in this sequence was not directly observed.  

**Applicability**  
This sequence is valid for this instance but does not generalize to all cases. Future tasks should verify if steps can be omitted or reordered without violating acceptance rules.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Product Assembly and Delivery Sequence

**Established Rules from Observations:**  
1. **Required Output Dependencies**: To deliver a qualified product, the workpiece must sequentially complete:  
   - `form_core` (core-forming)  
   - `shape_joint` (joint-shaping)  
   - `assemble_unit` (assembly)  
   - `calibrate_bench` (fixture calibration)  
   - `tune_unit` (tuning)  
   - `package_unit` (packaging)  
   These steps, combined with pre-existing `output:activate_joint` and `output:treat_core` in starting_stock, satisfy the delivery acceptance rule.  
2. **Submission Timing**: The `deliver` tool must be invoked **after** all required outputs are generated (confirmed via inspection of `available_outputs` before submission).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested**: Reordering independent operations (e.g., `calibrate_bench` before `assemble_unit`) may still succeed if dependencies are met. This trajectory’s sequence is one valid path, not the only one.  
- **Ruled Out**: Repeating a completed operation (e.g., re-running `form_core` after it was already completed) would permanently scrap the workpiece. This was avoided here.  

**Unresolved Cases**:  
- The exact acceptance rules for `deliver` are not explicitly defined in the public context. The trajectory assumes all `available_outputs` meet delivery criteria, but alternative rules (e.g., quality checks) could exist.  
- The role of `output:calibrate_bench` in the product’s acceptance is not clarified. It may be a prerequisite for `tune_unit` or `package_unit`, but this is inferred from the execution order.  

**Preserved Alternatives**:  
- If `output:calibrate_bench` is optional, skipping it might still allow delivery (untested).  
- Starting_stock’s `output:activate_joint` and `output:treat_core` may have been generated via alternative tools (e.g., `activate_joint` or `treat_core`), but their pre-presence in this case avoids redundant processing.  

This skill reflects the observed sequence and constraints, while reserving room for untested variations consistent with the rules.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Assembly-Station Output Production

**Observed Conditions & Supported Rules**  
- **Prerequisite Dependency**: The `assemble_unit` tool requires specific inputs to succeed. In this case, attempting `assemble_unit` after `shape_joint` and `treat_core` failed due to a "missing_processing_prerequisite" error, indicating incomplete or incorrect input preparation.  
- **Available Starting Stock**: The workpiece already included `output:activate_joint`, but the trajectory used `shape_joint` (producing `output:shape_joint`) instead. This suggests that `activate_joint` (not `shape_joint`) may be a required input for `assemble_unit`, or that `shape_joint` is not a valid intermediate step in this context.  
- **Core Treatment Path**: The `treat_core` step was executed, but no `form_core` step was taken. This implies that `form_core` (producing `output:form_core`) might be a prerequisite for `treat_core` or `assemble_unit`, though this is untested in the example.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: The correct sequence may involve using `output:activate_joint` (from starting stock) and `output:treat_core` (after `form_core` and `treat_core`) as inputs to `assemble_unit`. Alternatively, `shape_joint` might be a valid step if paired with other untested prerequisites.  
- **Ruled Out**: The combination of `shape_joint` and `treat_core` (without `form_core`) is insufficient for `assemble_unit`, as it caused the workpiece to be scrapped. This rules out the possibility that these two outputs alone satisfy the tool's requirements.  

**Alternative Explanations**  
- The `assemble_unit` tool may require `output:form_core` (not `treat_core`) as an input, or the core-forming and treatment steps may need to be reordered.  
- The presence of `output:activate_joint` in starting stock suggests that `shape_joint` (which produces a different output) was unnecessary, but this does not confirm whether `activate_joint` is a valid input for `assemble_unit`.  

**Actionable Insight**  
To produce `output:assemble_unit`, ensure all required inputs (likely including a properly formed and treated core, and an activated joint) are completed before invoking `assemble_unit`. Avoid redundant or conflicting steps like `shape_joint` unless explicitly required by the tool's dependencies.
</trajectory_skill>

<trajectory_skill id="R17">


### Provisional Skill: Packaging-Station Output Production

**Supported Rules:**
- To produce `output:package_unit`, the `tune_unit` operation must be completed before packaging. This is inferred from the failure at step 5, where `package_unit` was attempted without `output:tune_unit` in available_outputs, leading to irreversible scrapping due to a missing prerequisite.
- The observed sequence `activate_joint → shape_joint → assemble_unit → calibrate_bench` does not satisfy the acceptance rule for `package_unit`, as it lacks `output:tune_unit`.

**Applicability:**
- This rule applies to work orders targeting `output:package_unit` when `tune_unit` is not explicitly listed in starting_stock. The trajectory confirms that `tune_unit` is an independent legal operation that must precede packaging.

**Unresolved Cases:**
- The exact acceptance rule for `package_unit` (e.g., whether `tune_unit` is mandatory or if other dependencies exist) is not explicitly defined in the tool descriptions. Alternative explanations (e.g., missing `form_core` or `treat_core` validation) are ruled out by the starting_stock and intermediate observations.

**Observations:**
- Steps 1–4 completed `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, and `output:calibrate_bench`, but `output:tune_unit` was never executed. This omission directly caused the failure at step 5.
</trajectory_skill>