---
name: dependency-w02-r07
description: |
  Product-Nova Assembly Workflow using sequential prerequisite validation
---

### Provisional Skill: Product-Nova Assembly Workflow  
**Supported Rules:**  
- **Required Outputs:** `assemble_unit`, `tune_unit`, `activate_joint`, `shape_joint` (generated via sequential processing).  
- **Starting Stock:** `form_core`, `calibrate_bench`, `treat_core` are pre-available.  
- **Submission Tool:** `finish_work_order` is valid for product acceptance when all outputs are present.  

**Observations Establish:**  
1. The sequence `activate_joint → shape_joint → assemble_unit → tune_unit` generates necessary intermediate outputs without conflicts.  
2. `finish_work_order` successfully submits the product-nova target, confirming all required outputs are met.  
3. Work units are consumed linearly (4 units spent) with no irreversible failures.  

**Untested Possibility vs. Rules Out:**  
- **Untested:** Alternative orderings (e.g., `tune_unit` before `assemble_unit`) may or may not work; evidence does not confirm.  
- **Rules Out:** Reusing pre-available outputs (e.g., `form_core`) avoids redundant processing, and omitting any step in the sequence fails to meet acceptance rules.  

**Preserved Alternatives:**  
- The workflow assumes `assemble_unit` and `tune_unit` depend on prior joint processing (`activate_joint`, `shape_joint`).  
- The use of `finish_work_order` over `deliver` is specific to product-nova targets, not delivery orders.  

**Applicability:** Valid for product-nova tasks where starting stock includes `form_core`, `calibrate_bench`, and `treat_core`.

## Purpose
Orchestrates product-nova assembly using sequential prerequisite validation to enforce dependency order and output requirements.

## When to Use
For product-nova assembly tasks with pre-available core components (`form_core`, `calibrate_bench`, `treat_core`) requiring strict sequential processing of joint activation, shaping, assembly, and tuning.

## Inputs / Expected Context
- Starting stock: `form_core`, `calibrate_bench`, `treat_core`
- Acceptance rules requiring `assemble_unit`, `tune_unit`, `activate_joint`, `shape_joint`
- Access to sequential-prerequisite-validation for dependency enforcement

## Workflow
[reuse skill: sequential-prerequisite-validation | when: "product-nova assembly sequence" | provides: "validated dependency chain"]
1. Validate starting stock and acceptance rules
2. Execute sequential operations: `activate_joint → shape_joint → assemble_unit → tune_unit`
3. Use inspection to confirm intermediate outputs
4. Submit via `finish_work_order` when all required outputs are completed

## Verification
- Confirm `assemble_unit`, `tune_unit`, `activate_joint`, `shape_joint` in available_outputs
- Ensure operations executed in correct dependency order
- Validate submission via `finish_work_order` for product-nova targets

## Constraints / Guardrails
- **Strict Order Enforcement**: Sequence must follow `activate_joint → shape_joint → assemble_unit → tune_unit`
- **No Parallel Execution**: Dependent operations must execute sequentially
- **Premature Submission**: Submitting without complete outputs results in rejection
- **Resource Management**: Work units consumed per operation (4 units total)

## Output
Validated product-nova assembly outputs (`assemble_unit`, `tune_unit`, `activate_joint`, `shape_joint`) ready for submission via `finish_work_order`
