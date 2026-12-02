---
name: dependency-w01-r19
description: |
  Provisional Skill: Product-Nova Acceptance Requires Assembly and Packaging Outputs with Direct Processing
---

### Provisional Skill: Product-Nova Acceptance Requires Assembly and Packaging Outputs

**Purpose**  
Ensure product-nova deliverables meet acceptance criteria by executing direct single-output processing for required steps and packaging.

**When to Use**  
- Targeting `product-nova` with acceptance requiring `assemble_unit` and `package_unit`  
- Requires direct processing of single-output targets without prerequisites  

**Inputs / Expected Context**  
- Starting stock with no pre-existing outputs for `assemble_unit` or `package_unit`  
- Dedicated tools `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, and `package_unit` available  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: treat_core | provides: output:treat_core]  
2. [reuse skill: direct-single-output-processing | when: form_core | provides: output:form_core]  
3. [reuse skill: direct-single-output-processing | when: shape_joint | provides: output:shape_joint]  
4. [reuse skill: direct-single-output-processing | when: calibrate_bench | provides: output:calibrate_bench]  
5. [reuse skill: direct-single-output-processing | when: assemble_unit | provides: output:assemble_unit]  
6. [reuse skill: direct-single-output-processing | when: package_unit | provides: output:package_unit]  
7. Inspect to confirm all outputs are available via `episode_completed_operations`  
8. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `output:assemble_unit` and `output:package_unit` appear in `available_outputs`  
- Ensure no prerequisites were missing (as per acceptance rules)  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable for single-output targets with no prerequisites  
- Fails if prerequisites are missing or multiple outputs are required  
- Does not handle sequential workflows or dependencies  

**Output**  
- Both `output:assemble_unit` and `output:package_unit` produced via direct processing
