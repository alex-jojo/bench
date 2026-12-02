---
name: dependency-w04-r18
description: |
  Provisional Skill: Core Treatment and Activation Are Insufficient for Product Acceptance
---

### Provisional Skill: Core Treatment and Activation Are Insufficient for Product Acceptance  
**Supported Rules:**  
- **Core Preparation:** `treat_core` and `form_core` are prerequisites for core-related outputs.  
- **Joint Activation:** `activate_joint` is required for joint-related outputs.  
- **Tuning:** `tune_unit` contributes to functional readiness.  
- **Submission Requirement:** The `finish_work_order` tool requires all outputs in the product-solis acceptance rule (unobserved here).  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core material requires treatment and formation | provides: output:treat_core, output:form_core]  
2. Execute `tune_unit` to produce `output:tune_unit`.  
3. Execute `activate_joint` to produce `output:activate_joint`.  
4. Confirm all outputs are available via `inspect` before attempting submission.  

**Verification**  
- `inspect` confirms `output:treat_core`, `output:form_core`, `output:tune_unit`, and `output:activate_joint` are present in `available_outputs`.  
- `episode_completed_operations` lists all required operations as completed.  

**Constraints / Guardrails**  
- Core preparation must be completed before tuning or joint activation.  
- Cannot omit steps after core preparation without risking submission failure.  
- Reusing `core-preparation-sequence` ensures consistency across workflows.  

**Output**  
- Final state with `output:activate_joint` and other required outputs, ready for submission.
