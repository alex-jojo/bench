---
name: dependency-w10-r18
description: |
  Core Formation and Joint Preparation Sequence with Direct Tool Application
---

### Core Formation and Joint Preparation Sequence  
**Purpose**  
Execute core formation and joint preparation workflows by leveraging direct tool application when inputs are available in starting_stock, while handling required sequential dependencies.

**When to Use**  
- For workflows requiring core and joint components with direct tool application capabilities  
- When inputs like `treat_core`, `activate_joint`, or `shape_joint` are confirmed in `starting_stock`  
- For sequences needing `form_core` after prerequisite tool outputs  

**Inputs / Expected Context**  
- `starting_stock` containing `treat_core`, `activate_joint`, or `shape_joint` inputs  
- A work order targeting core/joint components or downstream assembly steps  

**Workflow**  
1. **[reuse skill: direct-tool-application | when: treat_core input available | provides: treated core output]**  
2. **[reuse skill: direct-tool-application | when: activate_joint in starting_stock | provides: activated joint output]**  
3. **[reuse skill: direct-tool-application | when: shape_joint input available | provides: shaped joint output]**  
4. Execute `form_core` after confirming `treat_core` and `shape_joint` outputs are in `available_outputs`.  
5. If product acceptance is required, proceed to `assemble_unit` and `tune_unit` as needed.  
6. **Submit** via `finish_work_order` for local targets or `deliver` for product orders.  

**Verification**  
- Confirm `treat_core`, `activate_joint`, and `shape_joint` outputs appear in `available_outputs` after direct tool application.  
- Validate `form_core` execution depends on prerequisite tool outputs.  
- Ensure no missing prerequisites (e.g., `calibrate_bench`) block downstream steps.  

**Constraints / Guardrails**  
- Direct tool application only valid when inputs are explicitly in `starting_stock`.  
- Single-use: Repeating tool steps after success scrapes the workpiece.  
- `form_core` requires both `treat_core` and `shape_joint` outputs, which must be explicitly produced.  
- Product acceptance may require additional steps like `assemble_unit` or `tune_unit`.  

**Output**  
Core/joint components ready for downstream assembly or direct submission based on work order requirements.
