<trajectory_skill id="R04">


### Provisional Skill: Shaped Joint Production

**Supported Rules & Applicability**  
- **Observation**: When the `output:activate_joint` is present in the starting stock, executing the `shape_joint` tool directly produces the required `output:shape_joint` without needing intermediate steps like `calibrate_bench` or `treat_core`.  
- **Submission**: The `finish_work_order` tool successfully submits the shaped joint output as the target, confirming it meets the acceptance rule for this local order.  

**Unresolved Cases**  
- **Untested Possibilities**: The trajectory does not confirm whether other tools (e.g., `tune_unit`, `package_unit`) could interfere or if additional prerequisites (e.g., calibration) are implicitly required in other scenarios.  
- **Alternative Explanations**: While this instance shows `shape_joint` suffices, the absence of other steps (e.g., `inspect` after `shape_joint`) does not rule out potential dependencies on unobserved conditions (e.g., resource constraints, hidden prerequisites).  

**Evidence-Ruled-Out Cases**  
- The need for `calibrate_bench` or `treat_core` is not required here, as their outputs were not part of the completed operations or submission.  

**Note**: This rule applies only to this instance. A single example cannot establish universal dependencies; further testing is needed to confirm if `shape_joint` always requires `output:activate_joint` or if other paths exist.
</trajectory_skill>

<trajectory_skill id="R05">


### Provisional Skill: Assembly-Station Output Production

**Supported Rules & Observations:**  
- **Required Output:** `output:assemble_unit` is the target.  
- **Observed Dependencies:** In this instance, `assemble_unit` was successfully executed **after** completing `treat_core`, `form_core`, and `shape_joint`, with `output:activate_joint` already present in the starting stock.  
- **Resource Usage:** Each processing step (treat_core, form_core, shape_joint, assemble_unit) consumed 1 work unit, totaling 4 units spent.  

**Applicability:**  
- The sequence `treat_core → form_core → shape_joint → assemble_unit` worked here, but the order of independent operations (e.g., `treat_core` and `shape_joint`) may be flexible.  
- `output:activate_joint` was a prerequisite (already present), but no evidence confirms it is strictly required for `assemble_unit` in all cases.  

**Unresolved Cases:**  
- **Untested Possibilities:** Could `assemble_unit` be executed without `treat_core` or `form_core`? Are other sequences (e.g., `shape_joint → treat_core`) valid?  
- **Ruled Out:** Repeating a completed operation (e.g., re-running `treat_core`) would scrap the workpiece, as observed in the rules.  

**Alternative Explanations:**  
- The success here may depend on unobserved dependencies (e.g., `treat_core` modifying a shared resource).  
- The presence of `output:activate_joint` in starting_stock may have bypassed a potential prerequisite for `assemble_unit`.  

**Action Plan:**  
To produce `output:assemble_unit`, process `treat_core`, `form_core`, and `shape_joint` (order TBD) if not already present, then execute `assemble_unit`. Inspect available outputs to confirm prerequisites before submission.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Tuning-Station Output Production

**Established Rules from Observations:**  
- The target `output:tune_unit` requires completing **shape_joint**, **assemble_unit**, **calibrate_bench**, and **tune_unit** in sequence, building on the pre-existing `output:activate_joint`, `output:form_core`, and `output:treat_core` in starting stock.  
- All intermediate steps (`shape_joint`, `assemble_unit`, `calibrate_bench`) are independent of one another but must precede `tune_unit` to satisfy its implicit input dependencies (inferred from successful execution order).  
- Submission via `finish_work_order` is valid once `output:tune_unit` is available.  

**Untested Possibilities:**  
- Whether `calibrate_bench` could be skipped if its output is not strictly required by downstream steps (not ruled out by this trajectory).  
- Whether reordering steps (e.g., `calibrate_bench` before `shape_joint`) would still succeed (not tested here).  

**Unruled-Out Cases:**  
- The necessity of `assemble_unit` and `calibrate_bench` for `tune_unit` is confirmed here, but their role in broader workflows remains untested.  
- Alternative paths leveraging pre-existing stock (e.g., skipping steps with redundant outputs) are not invalidated by this data.  

**Preserved Explanations:**  
- The sequence reflects a valid path for this instance but does not generalize to all cases (e.g., input dependencies may vary in other scenarios).  
- The success of this trajectory does not confirm that other sequences are invalid, only that this one works under the observed conditions.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Core-Processing and Assembly Sequence for Product Delivery**

**Established Rules from Observations:**  
- The workpiece must undergo **core treatment (`treat_core`)** and **core forming (`form_core`)** to generate foundational components.  
- **Joint shaping (`shape_joint`)** and **fixture calibration (`calibrate_bench`)** are required to prepare structural and operational interfaces.  
- **Assembly (`assemble_unit`)**, **tuning (`tune_unit`)**, and **packaging (`package_unit`)** finalize the product.  
- **Delivery (`deliver`)** is valid only after all seven intermediate outputs are completed, as confirmed by the terminal success.  

**Applicability:**  
- Starting with the pre-existing **activated joint** (from `starting_stock`), the sequence of steps in the trajectory demonstrates a valid path to delivery.  
- Independent operations (e.g., `calibrate_bench` before `assemble_unit`) are permissible, as the order of legal operations is flexible.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative sequences (e.g., skipping `calibrate_bench` if redundant) or combined steps (e.g., `treat_core` and `form_core` in reverse order) are not ruled out by this single example.  
- **Evidence-Ruled-Out Cases:** Repeating a completed operation (e.g., re-running `treat_core`) is invalid, as it would scrap the workpiece (per public instructions).  

**Preserved Explanations:**  
- The trajectory confirms that all seven processing steps are necessary for delivery in this instance, but a single example cannot confirm universal "always" or "never" rules.  
- The **activated joint** is a prerequisite, but no evidence exists to confirm whether other starting stocks (e.g., missing this output) would require additional steps.  

**Skill Summary:**  
To deliver a qualified product, complete `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` in any order after the pre-existing activated joint. Submit via `deliver` only when all outputs are present. Avoid repeating operations or submitting prematurely.
</trajectory_skill>

<trajectory_skill id="R12">


### Provisional Skill: Shaped Joint Production Dependency

**Supported Rule:**  
To produce the *shaped joint output* (`output:shape_joint`), the *formed core* (`output:form_core`) must be created. However, this alone is insufficient, as the attempt to run `shape_joint` failed due to a missing prerequisite.

**Observations:**  
- The trajectory confirms that `form_core` (step 2) was successfully executed, producing `output:form_core` alongside the existing `output:treat_core`.  
- The subsequent attempt to run `shape_joint` (step 4) resulted in irreversible failure (`candidate_void`), indicating a missing prerequisite for `shape_joint`.  

**Applicability:**  
- The evidence establishes that `form_core` is a **required but insufficient** step for `shape_joint`.  
- No other steps (e.g., `activate_joint`, `assemble_unit`, `calibrate_bench`) were executed in this trajectory, so their role as prerequisites remains **untested**.  

**Unresolved Cases:**  
- **Untested Possibilities:** The missing prerequisite could involve any unexecuted tool (e.g., `activate_joint`, `assemble_unit`, `tune_unit`) or additional processing rules not inferred from this trajectory.  
- **Ruled Out:** The assumption that `form_core` alone suffices for `shape_joint` is invalid based on the failure in step 4.  

**Alternative Explanations:**  
- The prerequisite might involve a dependency on `output:activate_joint` (joint activation) or a calibration step (`calibrate_bench`).  
- The failure could also stem from incomplete resource allocation (e.g., insufficient work units or calls), though the trajectory shows 23 work units and 30 remaining calls at the time of failure.  

**Preservation of Alternatives:**  
This instance does not confirm a universal dependency chain. Further testing is required to identify the exact prerequisite(s) for `shape_joint`.
</trajectory_skill>