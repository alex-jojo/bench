<trajectory_skill id="R05">


### Provisional Skill: Product-Luma Assembly Workflow

**Supported Rules**  
- **Form Core First**: The `form_core` operation must precede `assemble_unit` to generate required intermediate outputs (`output:form_core` and `output:treat_core`).  
- **Assembly as Final Step**: `assemble_unit` is necessary to produce `output:assemble_unit`, which is part of the product-luma acceptance rule.  
- **Submission Timing**: The `finish_work_order` tool must be used after completing `form_core` and `assemble_unit`, as confirmed by the terminal acceptance.  

**Applicability**  
- This sequence applies when the starting stock includes `output:treat_core` (as in this case) and the target is `product-luma`.  
- Independent operations like `inspect` or `calibrate_bench` are optional and do not affect the minimal path.  

**Unresolved Cases**  
- **Alternative Paths**: The necessity of `inspect` (used here) is unproven; the submission succeeded without it, suggesting it is not strictly required.  
- **Output Dependencies**: The acceptance rule for `product-luma` is not explicitly defined, but the trajectory implies it requires `output:form_core` and `output:assemble_unit`.  

**Evidence Summary**  
- **Confirmed**: `form_core` → `assemble_unit` → `finish_work_order` suffices for product-luma.  
- **Ruled Out**: Tools like `package_unit` or `tune_unit` are unnecessary for this target.  
- **Untested**: Whether `inspect` or other steps can be omitted in future instances.  

This skill preserves the observed sequence while acknowledging unresolved dependencies and alternative steps.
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

<trajectory_skill id="R18">


### Provisional Skill: Core Treatment, Joint Shaping, and Core Forming Are Insufficient for Product Acceptance

**Observed Conditions**:  
- The trajectory completed `treat_core`, `shape_joint`, and `form_core` operations, producing outputs `output:treat_core`, `output:shape_joint`, and `output:form_core`.  
- Submission via `finish_work_order` failed with a `publication_rejected` status, indicating the product-luma target was not met.  
- The work order required 3 new outputs (only 2 were completed), suggesting missing prerequisites for acceptance.  

**Supported Rules**:  
- Core treatment, joint shaping, and core forming are necessary but not sufficient steps for product-luma acceptance.  
- The acceptance rule for product-luma likely requires additional outputs (e.g., assembly, packaging, or tuning) not yet completed in this trajectory.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Assembly (`assemble_unit`), packaging (`package_unit`), or tuning (`tune_unit`) may be required to complete the product.  
- **Ruled Out**: The combination of `treat_core`, `shape_joint`, and `form_core` alone satisfies the product-luma acceptance rule (since submission failed despite these steps).  

**Alternative Explanations**:  
- The missing output could be a dependency of `finish_work_order` (e.g., a calibrated fixture or activated joint, though the latter was already present).  
- The order of operations may matter: e.g., assembly or tuning might need to precede core treatment.  

**Preserved Scope**:  
- Focus on completing all required outputs for product-luma (likely including assembly or packaging) before submission.  
- Avoid repeating failed steps (e.g., reusing `finish_work_order` without addressing missing prerequisites).
</trajectory_skill>