---
name: dependency-w04-r08
description: |
  Sequential execution of core preparation, joint activation, assembly, and delivery
---

### Sequential Processing for Product Delivery  
**Purpose**  
Execute core preparation, joint activation, assembly, tuning, packaging, and delivery in a predefined order for product delivery workflows.

**When to Use**  
- When delivering a product requiring `delivered` as the target.  
- When `form_core`, `treat_core`, and `calibrate_bench` are available in starting stock.  

**Inputs / Expected Context**  
- Starting stock with `form_core`, `treat_core`, and `calibrate_bench`.  
- No prior processing required for core preparation.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core preparation needed | provides: treated and formed core]  
2. Execute `activate_joint` to produce `output:activate_joint`.  
3. Execute `shape_joint` to produce `output:shape_joint`.  
4. Execute `assemble_unit` using joint outputs and core to produce `output:assemble_unit`.  
5. Execute `tune_unit` to produce `output:tune_unit`.  
6. Execute `package_unit` to produce `output:package_unit`.  
7. Confirm all outputs are available via `inspect` before submitting to `deliver`.  
8. Execute `deliver` to complete the work order.  

**Verification**  
- `inspect` confirms `output:form_core`, `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, and `output:package_unit` are present.  
- `episode_completed_operations` lists all required steps as completed.  

**Constraints / Guardrails**  
- Cannot reorder core preparation or joint activation steps.  
- Reusing `core-preparation-sequence` ensures consistency across workflows.  
- Missing prerequisites (e.g., omitted core preparation) prevent `deliver` from succeeding.  

**Output**  
- `output:deliver` as the final product of the sequence, ready for delivery acceptance.
