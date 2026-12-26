---
name: sequential-manufacturing-workflow-with-prerequisites
description: |
  A high-level manufacturing process requiring ordered steps with explicit prerequisite dependencies to produce a qualified product.
---

# Sequential Manufacturing Workflow with Prerequisite Dependencies  

## Purpose  
Define a structured workflow where each manufacturing operation depends on prior steps, ensuring all prerequisites are met before proceeding to avoid irreversible failures.  

## When to Use  
When executing a manufacturing task that requires a sequence of operations (e.g., core treatment, joint activation, assembly, calibration, tuning, packaging) with strict dependency chains. Applicable to work orders targeting products like `product-nova` or delivery acceptance.  

## Inputs / Expected Context  
- Starting stock with pre-existing outputs (e.g., `output:activate_joint`, `output:treat_core`)  
- Target output (e.g., `product-nova`, `output:package_unit`, `deliver`)  
- Available tools: `inspect`, `form_core`, `treat_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`, `deliver`  

## Workflow  
1. **Identify prerequisites** for the target output using `inspect` to verify available outputs and completed operations.  
2. **Execute operations in sequence**, ensuring each step's prerequisites are met (e.g., `activate_joint` before `shape_joint`, `form_core` before `assemble_unit`).  
3. **Validate intermediate outputs** after each step to confirm progress and avoid irreversible failures.  
4. **Complete all required outputs** for the target (e.g., `package_unit` for delivery, `tune_unit` for calibration).  
5. **Submit via `finish_work_order` or `deliver`** only when all prerequisites and acceptance rules are satisfied.  

## Verification  
- Confirm all required outputs are present in `available_outputs` via `inspect`.  
- Ensure no repeated operations or missing prerequisites that would trigger irreversible failure.  
- Verify submission tool (`finish_work_order`/`deliver`) matches the target output's acceptance rules.  

## Constraints / Guardrails  
- **Irreversible failure**: Repeating a completed operation or skipping a prerequisite permanently scraps the workpiece.  
- **Order dependency**: Operations like `shape_joint` require `activate_joint` first; `assemble_unit` depends on `form_core` and `treat_core`.  
- **Resource limits**: Each operation consumes work units; ensure sufficient resources before proceeding.  

## Output  
A qualified product (e.g., `product-nova`) or delivery acceptance, with all required outputs completed in the correct sequence and no unmet prerequisites.
