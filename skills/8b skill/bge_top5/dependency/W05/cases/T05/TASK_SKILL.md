<trajectory_skill id="R01">


### Provisional Skill: Direct Treated Core Production  
**Supported Rules:**  
- **Target-specific processing:** For a work order requiring `output:treat_core`, the `treat_core` tool directly produces the required output without prerequisites (e.g., `form_core` or `calibrate_bench`).  
- **Inspection confirmation:** After processing `treat_core`, an inspection step (`inspect`) confirms the output is available and valid.  
- **Submission via `finish_work_order`:** Once `output:treat_core` is available, the `finish_work_order` tool is the correct submission method for this target.  

**Applicability:**  
This rule applies only to work orders explicitly targeting `output:treat_core` with no additional outputs required (e.g., no packaging or assembly steps).  

**Unresolved Cases:**  
- **Alternative paths:** The trajectory does not test whether other sequences (e.g., `form_core` → `treat_core`) could also achieve the goal.  
- **Resource constraints:** The example uses 2 work units (treatment and submission), but efficiency might vary with different starting resources.  

**Evidence-Ruled Out:**  
- Steps like `calibrate_bench` or `assemble_unit` are unnecessary for this specific target.  
- Repeating `treat_core` or using `deliver` instead of `finish_work_order` would fail due to incorrect submission tools or missing outputs.  

**Preserved Alternatives:**  
- If the target required additional outputs (e.g., packaging), this skill would not apply.  
- Other tools (e.g., `shape_joint`) might be relevant in different contexts not observed here.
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

<trajectory_skill id="R13">


### Provisional Skill: Assembly-Station Prerequisites  
**Supported Rules**:  
- The `assemble_unit` tool requires **both** the `output:shape_joint` and `output:activate_joint` (already present in starting_stock) **and** the `output:calibrate_bench` to execute successfully.  
- The `treat_core` step is **not a prerequisite** for `assemble_unit`, as its completion did not resolve the missing_processing_prerequisite error.  

**Observations**:  
- The failed attempt to run `assemble_unit` (step 4) was triggered by a **missing prerequisite**, confirmed by the terminal cause `missing_processing_prerequisite`.  
- The `treat_core` output (step 2) was successfully generated but did not satisfy the requirements for `assemble_unit`, ruling out its necessity for this task.  

**Unresolved Cases**:  
- The exact prerequisite for `assemble_unit` remains undetermined. While `calibrate_bench` is a plausible candidate (as it is a common pre-processing step), this instance does not confirm it.  
- Alternative explanations (e.g., needing `form_core` or `tune_unit`) are not ruled out, as the trajectory lacks steps to test them.  

**Applicability**:  
This skill applies to work orders targeting `output:assemble_unit` where starting_stock includes `shape_joint` and `activate_joint`. It highlights the necessity of identifying and fulfilling all hidden prerequisites (e.g., `calibrate_bench`) to avoid premature failures.  

**Caveats**:  
A single failure does not confirm or deny dependencies. Independent operations like `calibrate_bench` may still be required, but this instance cannot verify them.
</trajectory_skill>

<trajectory_skill id="R16">


### Provisional Skill: Tuning-Station Output Dependency  
**Supported Rule**: To produce `output:tune_unit`, the `assemble_unit` operation must be completed before initiating `tune_unit`.  
**Applicability**: This rule applies when the target is a product or delivery order requiring `output:tune_unit` and the starting stock includes `form_core` and `treat_core` but not `assemble_unit`.  
**Observations**:  
- The trajectory failed at `tune_unit` due to a **missing processing prerequisite** (`terminal_cause": "missing_processing_prerequisite"`).  
- Prior steps included `activate_joint`, `calibrate_bench`, and `shape_joint`, but **`assemble_unit` was omitted**.  
- The starting stock already provided `form_core` and `treat_core`, which are prerequisites for `assemble_unit` (implied by the need to assemble before tuning).  

**Unresolved Cases**:  
- **Untested Possibility**: Could `tune_unit` depend on other outputs like `package_unit` or `calibrate_bench`? The evidence does not confirm or refute this.  
- **Ruled Out**: The failure was explicitly tied to a missing prerequisite, not resource exhaustion or incorrect tool use.  

**Alternative Explanations**:  
1. The `assemble_unit` step might be optional in some configurations, but the failure suggests it is required here.  
2. The `tune_unit` tool might implicitly depend on unobserved inputs (e.g., a calibrated fixture or shaped joint), but the failure diagnosis points to a direct prerequisite gap.  

**Recommendation**: Prioritize completing `assemble_unit` before invoking `tune_unit` in similar workflows.
</trajectory_skill>