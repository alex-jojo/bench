<trajectory_skill id="R01">


### Provisional Skill: Treated Core Production Workflow

**Supported Rule**  
To produce the `output:treat_core` target, the `treat_core` tool must be executed directly on the initial stock. This is confirmed by the trajectory where:  
- No prior processing steps (e.g., `form_core`, `calibrate_bench`) were required, as starting_stock had no listed operations.  
- The `treat_core` tool was called once, producing the required output immediately (observed in step 2).  
- Inspection (step 3) confirmed `output:treat_core` was available, and `finish_work_order` successfully submitted the result (step 4).  

**Applicability**  
This rule applies when the target is a standalone output (`output:treat_core`) and no prerequisites are mandated by the starting_stock or acceptance rules. The trajectory shows that `treat_core` does not depend on other operations in this specific case.  

**Unresolved Cases**  
- **Untested Possibility**: Could `form_core` or `calibrate_bench` be prerequisites in other scenarios? The evidence does not rule this out, as the starting_stock was explicitly described as having "no listed processing operation," leaving dependencies unverified.  
- **Evidence-Ruled-Out**: The trajectory confirms that `treat_core` does not require intermediate steps (e.g., shaping or activating joints) for this target. Requiring such steps would have been detected via inspection or failed submission.  

**Preserved Alternatives**  
Other workflows (e.g., `form_core` → `treat_core`) remain plausible but untested here. The observations only establish that `treat_core` is sufficient for this target under the given starting conditions.
</trajectory_skill>

<trajectory_skill id="R02">


### Provisional Skill: Form Core Output Production

**Supported Rule:**  
To produce the `output:form_core` target, the `form_core` tool must be executed once, as it directly generates the required output. This is confirmed by the trajectory where `form_core` was called after inspection revealed the absence of `output:form_core` in the starting stock (only `output:treat_core` was present). The successful execution of `form_core` added the required output to available resources, enabling submission via `finish_work_order`.

**Applicability:**  
- **Required Input:** No prior outputs are needed for `form_core` (it is a standalone process).  
- **Dependency:** The target `output:form_core` is not present in the starting stock (as noted in the initial state).  
- **Submission:** After `form_core` completes, `finish_work_order` is used to submit the target, as the delivery rule requires the named output (`output:form_core`) to be present.

**Unresolved Cases:**  
- **Untested Possibility:** If the starting stock already contained `output:form_core`, skipping `form_core` might be valid. However, this case is not observed here.  
- **Evidence-Ruled Out:** The trajectory confirms that `output:treat_core` alone does not satisfy the target, as it required explicit execution of `form_core` to meet the deliverable.  

**Alternative Explanations Preserved:**  
The trajectory does not rule out scenarios where `form_core` might fail or require additional prerequisites (e.g., calibration steps). However, in this instance, `form_core` was directly applicable and sufficient.
</trajectory_skill>

<trajectory_skill id="R06">


### Provisional Skill: Assemble Product-Vela with Core and Joint Processing

**Established Rules from Observations:**  
- The `shape_joint` operation must precede `assemble_unit` to generate required intermediate outputs (`output:shape_joint` → `output:assemble_unit`).  
- `calibrate_bench` is required to validate fixture readiness before final submission.  
- Pre-existing `output:activate_joint`, `output:form_core`, and `output:treat_core` in starting_stock eliminate the need for their reprocessing.  
- Submission via `finish_work_order` confirms product-vela acceptance when all required outputs are available.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `package_unit` or `tune_unit` could substitute for `calibrate_bench` (no evidence of their relevance here).  
- **Ruled Out:** Repeating operations like `form_core` or `treat_core` (scrapping risk) since their outputs were already present in starting_stock.  

**Unresolved Cases:**  
- The exact acceptance rule for "product-vela" is not explicitly defined (assumed to require `assemble_unit`, `calibrate_bench`, and pre-existing core/joint outputs).  
- Alternative sequences (e.g., `calibrate_bench` before `shape_joint`) are untested but not explicitly prohibited by the evidence.  

**Preserved Explanations:**  
- Success depends on completing `shape_joint`, `assemble_unit`, and `calibrate_bench` in this order, leveraging pre-existing stock.  
- Avoid redundant processing of already-supplied outputs to conserve work units.
</trajectory_skill>

<trajectory_skill id="R07">


### Provisional Skill: Tuning-Station Output Production

**Supported Rules & Observations**  
- To produce `output:tune_unit`, the sequence **activate_joint → shape_joint → calibrate_bench → tune_unit** was executed successfully in this instance.  
- The starting stock included `output:form_core`, `output:assemble_unit`, and `output:treat_core`, but these were not reused in the steps leading to `output:tune_unit`.  
- Inspection after `tune_unit` confirmed all required outputs (`output:tune_unit` and prior steps) were available, enabling submission via `finish_work_order`.  

**Applicability**  
- This sequence worked for this target, but dependencies are inferred from observed steps only.  
- No evidence confirms whether `calibrate_bench` is strictly required for `tune_unit` or if alternative paths (e.g., skipping calibration) could succeed.  

**Unresolved Cases**  
- **Untested Possibility**: Could `tune_unit` bypass `calibrate_bench` if the fixture was already calibrated?  
- **Evidence-Ruled Out**: Reusing `output:form_core` or `output:treat_core` for `tune_unit` was not attempted here, but their irrelevance to this target is not proven.  

**Preserved Alternatives**  
- Independent operations (e.g., `package_unit`, `deliver`) were not needed here but remain valid for other targets.  
- The order of `activate_joint` and `shape_joint` might be flexible if dependencies are not strictly enforced.  

This skill reflects the observed path for this specific target but avoids generalizing beyond the provided trajectory.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Product Assembly and Delivery Sequence

**Established Rules from Observations:**  
- **Required Output Dependencies**: The delivered product required the sequential completion of `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` after initializing with pre-existing `activate_joint` and `treat_core` outputs.  
- **Order of Operations**: The trajectory confirms that `form_core` must precede `assemble_unit`, and `calibrate_bench` must precede `tune_unit` to satisfy the acceptance rule for delivery.  
- **Resource Constraints**: The work order succeeded using exactly 7 calls (minimum required) and 6 work units, confirming efficiency within the given limits.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested**: Alternative sequences (e.g., reordering `calibrate_bench` before `assemble_unit`) or skipping steps (e.g., omitting `tune_unit` if not required by acceptance rules) are not validated here.  
- **Ruled Out**: Repeating a completed operation (e.g., re-running `form_core`) would permanently scrap the workpiece, as observed in the "processing is single-use" rule.  

**Preserved Alternatives**:  
- The acceptance rules for `deliver` are not explicitly defined here, so other combinations of outputs might satisfy delivery in different contexts.  
- The necessity of `calibrate_bench` and `tune_unit` is inferred from this trajectory but not proven to be universal.  

**Applicability**: This sequence applies to work orders starting with `activate_joint` and `treat_core` where delivery requires all six processed outputs. Independent operations (e.g., `inspect`) were not used here but remain valid for diagnostic purposes.
</trajectory_skill>