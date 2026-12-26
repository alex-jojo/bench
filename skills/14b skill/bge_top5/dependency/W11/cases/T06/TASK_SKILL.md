<trajectory_skill id="R01">


### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rule**:  
When the target is to produce `output:treat_core` and the starting stock contains no prior processing, the core-treatment station (`treat_core`) alone suffices to complete the work order. This is confirmed by the trajectory where `treat_core` was executed directly after initial inspection, producing the required output without intermediate steps.

**Applicability**:  
- **Inputs**: Unprocessed stock (as indicated by `starting_stock` stating "No listed processing operation has been performed").  
- **Operations**: `treat_core` is the only required processing step.  
- **Submission**: Use `finish_work_order` after confirming `output:treat_core` is available via inspection.  

**Unresolved Cases**:  
- **Untested Possibility**: Whether `treat_core` requires prior steps (e.g., `form_core`) in other contexts. The evidence here does not rule this out but also does not confirm it, as the starting stock was unprocessed.  
- **Alternative Explanation**: If the core-forming station (`form_core`) were a prerequisite in this instance, the trajectory would have included it. However, the successful outcome with only `treat_core` suggests it is not required here.  

**Observations**:  
- The trajectory confirms that `treat_core` produces the target output directly.  
- Reusing outputs or calibrating fixtures (`calibrate_bench`) was unnecessary in this case.  
- A single example cannot establish universal dependencies, so this rule applies to this specific configuration.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core Output Production

**Established Rules**  
- The `form_core` tool is required to produce the `output:form_core` target. Observations confirm that executing `form_core` successfully generates the required output (Step 2).  
- Inspection (`inspect`) is used to validate available outputs and confirm processing completion before submission (Steps 1 and 3).  
- The `finish_work_order` tool is used to submit the target once the required output is available (Step 4).  

**Applicability**  
- This sequence applies when the target is a single output (`output:form_core`) and the starting stock already includes prerequisites (e.g., `output:treat_core` was pre-present).  
- No other tools (e.g., `treat_core`, `calibrate_bench`) were required for this specific target, but their necessity in other contexts remains untested.  

**Unresolved Cases**  
- **Untested Possibility**: Whether `output:treat_core` is a prerequisite for `form_core` (though it was pre-present here, its role is unverified).  
- **Evidence-Ruled Out**: No need for assembly, packaging, or joint-related tools for this target.  

**Alternative Explanations**  
- The presence of `output:treat_core` in starting stock might be coincidental or unrelated to `form_core` execution.  
- Other workflows (e.g., involving `treat_core` as a dependent step) could exist but are not confirmed by this trajectory.  

**Preserved Dependencies**  
- `form_core` → `output:form_core` (directly observed).  
- `inspect` confirms post-processing state before submission.  

**Note**: This skill is specific to the `output:form_core` target and does not generalize to other product rules or dependencies not tested here.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules:**  
- To produce `output:assemble_unit`, the `form_core` operation must be completed first. This is evidenced by the trajectory where `form_core` was executed before `assemble_unit`, and `output:form_core` was available when `assemble_unit` was processed.  
- The `treat_core` output was already present in the starting stock, eliminating the need to process it explicitly.  

**Applicability:**  
- This rule applies when the target is `output:assemble_unit` and `treat_core` is pre-existing. The `form_core` step is mandatory to generate the required intermediate output for assembly.  

**Unresolved Cases:**  
- **Untested Possibilities:** Whether `calibrate_bench`, `shape_joint`, or other tools are prerequisites for `assemble_unit` in different configurations (not required here).  
- **Ruled Out:** `assemble_unit` cannot be completed without `form_core` in this instance, as attempting it without `form_core` would fail (per the irreversible failure rule).  

**Alternative Explanations Preserved:**  
- The trajectory does not confirm if `form_core` is universally required for `assemble_unit` across all scenarios (e.g., if `treat_core` were missing). This example only establishes a dependency under the given starting conditions.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Core Formation Prerequisites

**Observed Conditions:**  
- The `form_core` operation failed with a `missing_processing_prerequisite` error after completing `shape_joint`, `calibrate_bench`, and `tune_unit`.  
- Available outputs at failure: `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`.  
- The required output `output:form_core` was never produced.  

**Established Rules:**  
- The sequence `shape_joint → calibrate_bench → tune_unit` is insufficient to satisfy `form_core`'s prerequisites.  
- The `form_core` tool requires at least one unmet input (not explicitly listed in available outputs).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The `form_core` prerequisite is not satisfied by `shape_joint`, `calibrate_bench`, or `tune_unit` alone.  
- **Untested:** Whether `treat_core` (unexecuted in this trajectory) or other untried operations (e.g., `assemble_unit`, `package_unit`) are required for `form_core`.  

**Alternative Explanations Preserved:**  
- The missing prerequisite could involve an untested tool (e.g., `treat_core`) or a dependency on a different order of operations.  
- The `form_core` input requirements may include a combination of untested prerequisites (e.g., `output:calibrate_bench` + `output:treat_core`).  

**Note:** A single failure does not confirm or refute the necessity of any specific tool. Reordering steps or adding untested operations (e.g., `treat_core`) remains viable for future attempts.
</trajectory_skill>

<trajectory_skill id="R13">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules:**
- To produce `output:assemble_unit`, prerequisites likely include completing `form_core` and `treat_core` (as inferred from the failure to assemble_unit despite completing treat_core but missing form_core in available outputs).
- `assemble_unit` requires all outputs in its acceptance rule, which may include `form_core`, `treat_core`, and other untested dependencies.

**Applicability:**
- This rule applies when the workpiece lacks `form_core` (not present in starting_stock or generated in the trajectory) and attempts to assemble_unit fail due to missing prerequisites.
- Independent operations like `calibrate_bench`, `tune_unit`, and `shape_joint` can be performed in parallel but do not fulfill assembly-unit prerequisites.

**Unresolved Cases:**
- The exact acceptance rule for `assemble_unit` is not explicitly observed. While `treat_core` was completed, the missing `form_core` (not generated in the trajectory) likely caused the failure. Alternative explanations (e.g., missing `package_unit` or `activate_joint`) are ruled out by the observed starting_stock and available_outputs.
- A single example cannot confirm whether `form_core` is universally required for `assemble_unit` or if other configurations might bypass it.
</trajectory_skill>