---
name: dependency-w03-r08
description: |
  Product Delivery Workflow with Packaging Dependency
---

### Product Delivery Workflow with Packaging Dependency

**Purpose**  
Execute sequential processing for product delivery, ensuring all required outputs are completed before submission.

**When to Use**  
When delivering a product requiring `output:package_unit` as the final step, with pre-existing `treat_core`, `form_core`, and `calibrate_bench` in starting_stock.

**Inputs / Expected Context**  
- Starting_stock must include `output:treat_core`, `output:form_core`, and `output:calibrate_bench`.  
- Workpiece must have `output:activate_joint`, `output:shape_joint`, and `output:assemble_unit` from prior steps.

**Workflow**  
1. [reuse skill: direct-tool-execution | when: activate_joint | provides: activate_joint output]  
2. [reuse skill: direct-tool-execution | when: shape_joint | provides: shape_joint output]  
3. [reuse skill: direct-tool-execution | when: assemble_unit | provides: assemble_unit output]  
4. [reuse skill: direct-tool-execution | when: tune_unit | provides: tune_unit output]  
5. [reuse skill: dependency-w03-r17 | when: package_unit | provides: packaging-station output]  
6. Use `deliver` to submit the final product.

**Verification**  
- Confirm `output:package_unit` is available via inspection after step 5.  
- Validate all required outputs for delivery acceptance before submission.

**Constraints / Guardrails**  
- `package_unit` depends on `tune_unit` output; omitting this step causes failure.  
- Starting_stock must include pre-formed core and calibrated fixture.  
- Submission requires all outputs in the delivery acceptance rule.

**Output**  
- `output:package_unit` for delivery acceptance.  
- Final submission via `deliver` tool.
