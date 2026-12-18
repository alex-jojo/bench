<trajectory_skill id="R04">


### Provisional Skill: Direct Shaping of Joint When Activated Joint is Available  
**Supported Rules:**  
- If the **activated joint** (output:activate_joint) is present in starting_stock, the **shape_joint** tool can be applied directly to produce the **shaped joint** (output:shape_joint) without requiring intermediate steps like calibration or core-forming.  
- Inspection (**inspect**) is necessary to confirm the availability of required outputs before submission.  
- Submission via **finish_work_order** is valid if the target output (output:shape_joint) is achieved and no further processing is needed.  

**Applicability:**  
This rule applies specifically to work orders where the target is **output:shape_joint** and the **activated joint** is already in starting_stock. It does not generalize to cases requiring additional components (e.g., core-forming, calibration).  

**Unresolved Cases:**  
- If the activated joint is absent, alternative steps (e.g., activating it via **activate_joint**) may be required, but this scenario is not tested here.  
- The role of **inspect** in verifying prerequisites for other tools (e.g., **assemble_unit**, **tune_unit**) remains unexplored in this trajectory.  

**Evidence Rules Out:**  
- Unnecessary use of tools like **calibrate_bench** or **form_core** in this case, as the target did not require them.  
- Repeating completed operations (e.g., reusing **shape_joint** after output:shape_joint is already produced) would scrap the workpiece, but this was avoided.  

**Alternative Explanations:**  
- The success could depend on the starting_stock configuration (activated joint pre-present) rather than the tool sequence.  
- The **finish_work_order** submission might have succeeded even without explicit inspection of all outputs, but the trajectory confirms inspection was performed.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production Sequence

**Supported Rules:**  
To produce the `output:assemble_unit` (assembly-station output), the following steps must be executed in sequence:  
1. **Treat the core** (`treat_core`) to generate `output:treat_core`.  
2. **Form the core** (`form_core`) to generate `output:form_core`.  
3. **Shape the joint** (`shape_joint`) to generate `output:shape_joint`.  
4. **Assemble the unit** (`assemble_unit`) using the prerequisites from steps 1–3 to generate `output:assemble_unit`.  
5. **Submit** via `finish_work_order` to complete the work order.  

**Applicability:**  
This sequence is required when the starting stock includes the `output:activate_joint` (already present) but lacks the core and joint outputs needed for assembly. The observed trajectory confirms that these steps are necessary to satisfy the acceptance rule for `output:assemble_unit`.  

**Unresolved Cases:**  
- **Alternative Order:** Could steps like `calibrate_bench` or `tune_unit` be inserted without disrupting the sequence? The evidence does not rule this out, as the trajectory did not include such steps.  
- **Redundancy:** Could `treat_core` or `form_core` be omitted? The terminal success rules this out, as skipping these steps would leave missing prerequisites for `assemble_unit`.  

**Observations:**  
- The trajectory’s success depends on completing all four processing steps before submission.  
- The `assemble_unit` step explicitly requires the outputs from `treat_core`, `form_core`, and `shape_joint` (implied by the available_outputs list post-assembly).  
- The `finish_work_order` tool was correctly used to finalize the task, aligning with the target’s acceptance rule.  

**Caveats:**  
This sequence is validated for the given instance but cannot be generalized as an "always" rule. Other work orders may have different dependencies.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Tuning-Station Output Production  
**Supported Rules**:  
- **Dependency Chain**: To produce `output:tune_unit`, the following steps must be executed in sequence:  
  1. `shape_joint` (produces `output:shape_joint`).  
  2. `assemble_unit` (produces `output:assemble_unit`).  
  3. `calibrate_bench` (produces `output:calibrate_bench`).  
  4. `tune_unit` (requires the above outputs as prerequisites, producing `output:tune_unit`).  
- **Submission**: Use `finish_work_order` to submit the final product once all required outputs are available.  

**Observations**:  
- The trajectory confirms that executing `shape_joint`, `assemble_unit`, and `calibrate_bench` before `tune_unit` leads to successful completion of the work order.  
- The starting stock included `output:activate_joint`, `output:form_core`, and `output:treat_core`, but these were not used in the steps, suggesting they are irrelevant to the target deliverable.  

**Unresolved Cases**:  
- **Alternative Explanation**: The `tune_unit` tool might require additional inputs not explicitly inferred here (e.g., indirect dependencies). However, the evidence does not rule out this possibility.  
- **Untested Possibility**: The sequence of `shape_joint`, `assemble_unit`, and `calibrate_bench` could be reordered or omitted in other contexts, but this trajectory does not validate or invalidate such variations.  

**Applicability**: This rule applies to work orders targeting `output:tune_unit` where the starting stock includes `output:activate_joint`, `output:form_core`, and `output:treat_core`. Adjustments may be needed for different starting conditions.
</trajectory_skill>

<trajectory_skill id="R11">


### Skill: Formed Core Production Requirements  
**Supported Rules**:  
- To produce `output:form_core`, the workpiece must have both `output:shape_joint` (from `shape_joint`) and `output:calibrate_bench` (from `calibrate_bench`) as prerequisites.  
- The `form_core` tool cannot be executed without these inputs, as evidenced by the terminal failure in the trajectory.  
- The `finish_work_order` tool must be used for submission once all required outputs (`output:form_core`) are achieved.  

**Applicability**:  
This rule applies to work orders targeting `output:form_core` where the starting stock includes `output:activate_joint` but requires additional steps (e.g., calibration, joint shaping) to meet the tool’s prerequisites.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `calibrate_bench` is a mandatory prerequisite for `form_core` or if other unobserved tools (e.g., `treat_core`, `assemble_unit`) might also be required.  
- The failure could also stem from untested dependencies (e.g., resource constraints or missing intermediate steps).  

**Observations**:  
- The failed `form_core` attempt in the trajectory rules out the possibility of completing it without `output:calibrate_bench` or `output:shape_joint`.  
- The sequence `shape_joint → calibrate_bench → form_core` is implied as necessary but not explicitly validated.  
- The `inspect` tool confirms that `output:shape_joint` was available, but the missing `calibrate_bench` output caused the failure.  

**Caveats**:  
A single trajectory cannot establish an "always" rule. Alternative explanations (e.g., insufficient work units, tool-specific constraints) remain possible but are not ruled out by the evidence.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Shaped Joint Production Dependency  
**Supported Rules**:  
- To produce `output:shape_joint`, the following must be completed:  
  1. `form_core` (to generate the formed core).  
  2. `calibrate_bench` (to ensure fixture calibration).  
  3. `treat_core` (as stated in starting_stock, already available).  
- These three outputs are required for the `shape_joint` tool, as their absence correlates with the terminal failure (missing_processing_prerequisite).  

**Applicability**:  
This rule applies to work orders targeting `output:shape_joint` where `treat_core` is pre-existing. It assumes the `shape_joint` tool depends on the combination of `form_core`, `calibrate_bench`, and `treat_core`.  

**Unresolved Cases**:  
- **Untested Possibility**: The `shape_joint` tool might require additional inputs (e.g., `activate_joint` or `assemble_unit`) not accounted for in this trajectory.  
- **Alternative Explanation**: The failure could stem from an unobserved dependency in the fixed acceptance rules (e.g., a missing intermediate step or resource constraint).  

**Observations**:  
- The trajectory confirms `form_core` and `calibrate_bench` are completed, but `shape_joint` fails despite `treat_core` being present.  
- The terminal cause (`missing_processing_prerequisite`) rules out incomplete execution of the listed steps as the sole failure factor.  

**Caveat**: A single failure does not establish an "always" rule. Further evidence is needed to confirm if additional prerequisites or step ordering are required.
</trajectory_skill>