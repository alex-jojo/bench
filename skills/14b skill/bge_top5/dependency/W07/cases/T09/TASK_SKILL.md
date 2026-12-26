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

<trajectory_skill id="R08">


### Provisional Skill: Product Delivery Workflow

**Established Rules:**  
- To deliver the product, the sequence **form_core → assemble_unit → calibrate_bench → tune_unit → package_unit** must be completed, with all outputs available before submission.  
- Pre-existing starting_stock outputs (`output:treat_core`, `output:activate_joint`, `output:shape_joint`) are prerequisites for the workflow, as they were already present and used in the process.  
- The `deliver` tool is valid only after all required outputs (`output:form_core`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) are generated.  

**Applicability:**  
- The steps are necessary for delivery, but their order may be flexible (as independent operations can be reordered per instructions).  
- Work units and calls are conserved by avoiding redundant steps (e.g., no repeated processing).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `calibrate_bench` be performed earlier (e.g., before `assemble_unit`) without failure? The evidence does not rule this out.  
- **Ruled Out:** Repeating a completed operation (e.g., `form_core` again) would scrap the workpiece, as observed in the rules.  

**Alternative Explanations Preserved:**  
- The order of independent steps (e.g., `tune_unit` vs. `package_unit`) might vary in other valid workflows.  
- Other starting_stock combinations might bypass `form_core` if `treat_core` suffices, but this case required it.  

This skill reflects the observed dependencies and constraints without overgeneralizing beyond the single example.
</trajectory_skill>

<trajectory_skill id="R09">


### Provisional Skill: Product Delivery Workflow

**Established Rules from Observations:**  
- To deliver a product, the workpiece must have the following outputs:  
  `output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`, alongside the pre-existing `output:activate_joint` and `output:treat_core` from starting_stock.  
- The sequence observed in this episode was:  
  `form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver`.  

**Untested Possibilities:**  
- Alternative orderings of independent operations (e.g., `calibrate_bench` before `assemble_unit`) may be valid but were not tested in this case.  
- Redundancy in steps (e.g., whether `calibrate_bench` is strictly required) remains unproven.  

**Ruled-Out Cases:**  
- Repeating a completed operation (e.g., re-running `form_core` after it was already produced) would permanently scrap the workpiece, as per the rules.  
- Delivering before completing all six processing steps (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) is invalid, as the terminal outcome confirms success only after all were completed.  

**Limitations:**  
This single example does not confirm that the observed sequence is the only valid path. Other workflows may exist but were not tested here.
</trajectory_skill>

<trajectory_skill id="R10">


### Provisional Skill: **Product Delivery Requires Full Processing Chain Completion**

**Supported Rules:**  
- **Observation:** The successful delivery in this trajectory required completing all processing steps (`treat_core`, `form_core`, `assemble_unit`, `tune_unit`, `calibrate_bench`, `package_unit`) in addition to the pre-existing `shaped_joint` and `activated_joint` from starting stock.  
- **Applicability:** For delivery acceptance, all outputs in the product's acceptance rule must be present. This includes both pre-existing starting stock outputs and newly processed outputs.  

**Unresolved Cases:**  
- **Untested Possibility:** Could some steps (e.g., `calibrate_bench`) be omitted if alternative dependencies exist?  
- **Ruled Out:** Repeating a completed operation (e.g., re-running `treat_core`) would irreversibly scrap the workpiece, as confirmed by the irreversible failure condition in the tool definitions.  

**Alternative Explanations Preserved:**  
- The order of independent operations (e.g., `tune_unit` vs. `calibrate_bench`) may vary, but this trajectory’s sequence was valid.  
- The acceptance rule’s exact composition (e.g., whether `calibrate_bench` is mandatory) is inferred from this case but not explicitly stated in the public context.  

**Key Constraint:**  
A single successful example does not confirm universal rules. Other trajectories may reveal exceptions (e.g., optional steps or different starting stock requirements).
</trajectory_skill>

<trajectory_skill id="R20">


### Provisional Skill: Delivery Precondition Verification

**Observed Conditions**:  
- Starting stock included `output:form_core`, `output:shape_joint`, `output:treat_core`, and `output:activate_joint`.  
- Steps executed: `assemble_unit` → `tune_unit` → `calibrate_bench` → `deliver`.  
- Delivery failed with `publication_rejected`, indicating incomplete acceptance criteria.  
- Available outputs at delivery attempt included `output:assemble_unit`, `output:tune_unit`, `output:calibrate_bench`, but not `output:package_unit`.  

**Supported Rules**:  
1. **Delivery requires all outputs in the acceptance rule** (unspecified but implied by rejection).  
2. **`package_unit` is likely a required precursor to delivery** (not executed in the trajectory).  
3. **Independent operations** (e.g., `calibrate_bench`) can be reordered but do not substitute for missing required outputs.  

**Untested Possibility**:  
- The acceptance rule might require `output:package_unit` alongside other steps, which was not tested in this trajectory.  

**Evidence-Ruled-Out Cases**:  
- Delivering without executing `package_unit` is insufficient for acceptance (per the rejection).  
- Repeating steps like `assemble_unit` would scrap the workpiece (per instructions).  

**Alternative Explanations**:  
- The acceptance rule might involve additional untested steps (e.g., `tune_unit` or `inspect`).  
- The `inspect` tool could clarify required outputs but was not used here.  

**Applicability**:  
This skill applies to work orders requiring delivery, emphasizing verification of all acceptance-rule outputs before submission.
</trajectory_skill>