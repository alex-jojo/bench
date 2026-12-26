<trajectory_skill id="R03">


### Provisional Skill: Direct Joint Activation for Target Output

**Established Rules**:  
- When the target is to produce `output:activate_joint` and no prior processing is required (as indicated by `starting_stock` having no listed operations), the `activate_joint` tool alone suffices to meet the target.  
- Inspection after activation confirms the output is available, enabling submission via `finish_work_order` without additional steps.  

**Applicability**:  
- This applies to work orders where the target is `output:activate_joint` and no prerequisites (e.g., shaped joints, calibrated fixtures) are mandated by the acceptance rules.  

**Untested Possibilities**:  
- Whether `activate_joint` depends on implicit prerequisites (e.g., fixture calibration) in other scenarios.  
- Whether alternative sequences (e.g., shaping then activating) could also succeed.  

**Evidence-Ruled-Out Cases**:  
- The need for intermediate steps like `shape_joint` or `calibrate_bench` in this specific instance, as their absence did not prevent success.  

**Unresolved Cases**:  
- Generalization beyond this single example (e.g., if prior steps were required in other configurations).  

**Preserved Alternatives**:  
- Other trajectories might require additional processing (e.g., core treatment or assembly) for different targets, but this case does not confirm or refute those dependencies.
</trajectory_skill>

<trajectory_skill id="R04">


### Provisional Skill: Direct Shaping of Activated Joints

**Established Rule:**  
When the required output is `output:shape_joint` and `output:activate_joint` is present in starting_stock, the `shape_joint` tool can be applied directly to produce the required output without intermediate steps. The trajectory confirms this path succeeds with minimal calls (inspect → shape_joint → inspect → submit).

**Observations:**  
- The initial `inspect` confirmed `output:activate_joint` was available.  
- Applying `shape_joint` immediately generated `output:shape_joint`, fulfilling the target.  
- No calibration, core-treatment, or assembly steps were needed for this specific goal.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The need for `calibrate_bench`, `treat_core`, or `assemble_unit` in this specific scenario. These tools were available but unused, and their absence did not prevent success.  
- **Untested:** Whether other tools (e.g., `tune_unit`, `package_unit`) might be required in different configurations or if `shape_joint` depends on prerequisites not present here (e.g., a calibrated fixture).  

**Limitations:**  
This single example does not establish that `shape_joint` *always* bypasses intermediate steps. Alternative explanations (e.g., `calibrate_bench` might be optional here) remain plausible without further evidence.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Product-Nova Assembly Workflow

**Established Rules from Observations**  
- To produce a qualified `product-nova`, the workpiece must have:  
  - `output:form_core` (pre-existing in starting_stock)  
  - `output:treat_core` (pre-existing in starting_stock)  
  - `output:activate_joint` (requires `shape_joint` as a prerequisite)  
  - `output:shape_joint` (independent of other steps)  
  - `output:assemble_unit` (independent of other steps)  
  - `output:tune_unit` (independent of other steps)  

- **Submission** requires all six outputs listed above and uses `finish_work_order` when conditions are met.  

**Applicability**  
- The sequence `activate_joint → shape_joint → assemble_unit → tune_unit` was sufficient in this case, but independent operations (e.g., `assemble_unit` before `shape_joint`) are allowed per instructions.  
- Pre-existing `form_core` and `treat_core` eliminated the need for `form_core` or `treat_core` processing in this instance.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `calibrate_bench` or `package_unit` be required in other scenarios? (Not ruled out here.)  
  - Could `shape_joint` be omitted if `activate_joint` is skipped? (Not tested; `activate_joint` might depend on `shape_joint`.)  

- **Evidence-Ruled-Out**:  
  - Repeating steps (e.g., re-running `activate_joint`) would scrap the workpiece (per instructions, not observed here).  
  - Submitting before all six outputs are present would fail (implied by successful submission only after all steps).  

**Alternative Explanations**  
- The order of `assemble_unit` and `tune_unit` might be interchangeable if dependencies are not strictly enforced.  
- `form_core` and `treat_core` might be generated via other workflows if not pre-supplied.  

**Preserved Constraints**  
- All processing steps are single-use; re-attempts invalidate the workpiece.  
- Submission via `finish_work_order` is mandatory once all required outputs are present.
</trajectory_skill>

<trajectory_skill id="R11">


### Provisional Skill: Forming the Core Requires Prerequisite Processing

**Observations:**  
- The trajectory shows that attempting to run `form_core` after `shape_joint` resulted in a permanent workpiece failure (`candidate_void`).  
- The `inspect` steps confirmed availability of `output:activate_joint` (from starting stock) and `output:shape_joint` (from prior processing).  
- The system explicitly cited `"missing_processing_prerequisite"` as the terminal cause, indicating `form_core` required unmet inputs or prior steps.  

**Supported Rules:**  
- `form_core` cannot be executed without fulfilling its unobserved prerequisites. The presence of `output:activate_joint` and `output:shape_joint` was insufficient.  
- Processing steps are irreversible; attempting `form_core` without required inputs scrapped the workpiece.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The assumption that `output:activate_joint` and `output:shape_joint` alone suffice for `form_core` is invalid.  
- **Untested:** Whether other prerequisites (e.g., `calibrate_bench`, `treat_core`, or a different input order) might enable `form_core` remains unresolved.  

**Alternative Explanations:**  
- The `form_core` tool may require additional inputs (e.g., a calibrated fixture or treated core) not present in this trajectory.  
- The required input might involve a different processing sequence (e.g., `treat_core` before `form_core`).  

**Applicability:**  
This rule applies to any task requiring `output:form_core`, necessitating inspection of prerequisites beyond the observed steps in this case.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Shaped Joint Production Prerequisites

**Observed Conditions**:  
- The target `output:shape_joint` requires unmet prerequisites.  
- Attempting `shape_joint` after `form_core` and with `output:treat_core` present in starting stock resulted in irreversible failure (`candidate_void`).  
- The system reported `missing_processing_prerequisite`, indicating insufficient inputs for `shape_joint`.  

**Established Rules**:  
- `shape_joint` cannot be executed solely with `output:form_core` and `output:treat_core` (as tested here).  
- The failure confirms that `shape_joint` depends on additional untested inputs or prior operations not present in this trajectory.  

**Untested Possibilities**:  
- A prerequisite like `activate_joint` (which produces `output:activate_joint`) may be required but was not attempted here.  
- Alternative dependencies (e.g., `assemble_unit` or `tune_unit`) could exist but remain unverified.  

**Unresolved Cases**:  
- No evidence rules out the need for `activate_joint` or other tools as prerequisites for `shape_joint`.  
- The exact input requirements for `shape_joint` are not fully specified by this example.  

**Preserved Alternatives**:  
- The failure does not confirm that `shape_joint` is impossible; it only confirms that the tested sequence was incomplete.  
- Future attempts should test whether `activate_joint` or other operations resolve the missing prerequisite.
</trajectory_skill>