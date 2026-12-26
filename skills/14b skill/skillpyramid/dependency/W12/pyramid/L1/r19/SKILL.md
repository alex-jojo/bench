---
name: dependency-w12-r19
description: |
  Provisional Skill: **Product-orion Assembly Workflow with Prerequisite Validation**
---

### Provisional Skill: **Product-orion Assembly Workflow with Prerequisite Validation**

**Observed Conditions & Supported Rules**  
- The trajectory shows that completing `shape_joint`, `calibrate_bench`, and `assemble_unit` (3 steps) with available outputs `[output:assemble_unit, output:calibrate_bench, output:shape_joint]` **does not satisfy** the product-orion acceptance criteria.  
- Submission via `finish_work_order` at this stage resulted in `publication_rejected`, indicating missing prerequisites for the target product.  

**Evidence-Ruled-Out Possibility**  
- The assumption that `assemble_unit` alone (or combined with the initial stock) suffices for product-orion acceptance is invalid. The acceptance rule likely requires additional outputs beyond those produced in the observed steps.  

**Untested Possibilities**  
- The product-orion acceptance rule may require **post-assembly processing** (e.g., `package_unit`, `tune_unit`) or **calibration dependencies** (e.g., `calibrate_bench` must precede or accompany specific steps).  
- Alternative orderings of independent operations (e.g., `package_unit` before `assemble_unit`) might resolve the rejection, though this remains untested.  

**Unresolved Cases**  
- The exact acceptance rule for `product-orion` is not explicitly defined in the trajectory. The rejection could stem from missing outputs (e.g., `output:package_unit`), incomplete calibration, or unmet quality thresholds.  
- The role of `treat_core` and `form_core` in the final product is unclear; their presence in starting_stock does not guarantee they satisfy acceptance conditions.  

**Actionable Insight**  
To meet the product-orion target, **post-assembly steps** (e.g., packaging, tuning) are likely required. Future attempts should test whether completing `package_unit` or `tune_unit` resolves the rejection, while preserving the observed intermediate steps.

## Workflow
1. [reuse skill: core-treatment-activation-validation | when: core/joint prerequisites needed | provides: treated core, activated joint, validated dependencies]
2. Execute `shape_joint` to produce `output:shape_joint` (joint shaping)
3. Execute `calibrate_bench` to produce `output:calibrate_bench` (fixture calibration)
4. Execute `assemble_unit` to produce `output:assemble_unit` (assembly)

## Verification
- Confirm availability of `output:assemble_unit`, `output:calibrate_bench`, and `output:shape_joint` post-processing
- Ensure `core-treatment-activation-validation` completes successfully before dependent operations
- Ensure no processing errors or workpiece scrapping during execution

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- `core-treatment-activation-validation` must complete before `form_core` or `shape_joint`
- Prerequisite validation must occur before dependent operations (e.g., `form_core` requires `treat_core`, `shape_joint` requires `activate_joint`)
