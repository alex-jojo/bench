---
name: dependency-w03-r05
description: |
  Provisional Skill: Core and Joint Preparation Followed by Assembly and Submission with Direct Tool Execution
---

### Provisional Skill: Core and Joint Preparation Followed by Assembly and Submission with Direct Tool Execution  
**Purpose**  
Execute core and joint preparation steps using direct tool execution, then assemble and submit the final product.  

**When to Use**  
For product-luma workflows requiring core treatment, core formation, joint activation, and joint shaping via direct tool execution, followed by assembly and submission.  

**Inputs / Expected Context**  
- No prerequisites required for direct tool execution steps.  
- Core and joint outputs from direct tool execution.  
- No pre-requisite outputs required for initial steps.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: treat_core | provides: output:treat_core]  
2. [reuse skill: direct-tool-execution | when: form_core | provides: output:form_core]  
3. [reuse skill: direct-tool-execution | when: activate_joint | provides: output:activate_joint]  
4. [reuse skill: direct-tool-execution | when: shape_joint | provides: output:shape_joint]  
5. Execute `assemble_unit` to combine core and joint outputs into a unit.  
6. Submit the final product using `finish_work_order` to meet product-luma acceptance criteria.  

**Verification**  
Confirm outputs from direct tool execution steps (e.g., `output:treat_core`, `output:form_core`) are available in `available_outputs`. Verify `assemble_unit` completes successfully and `finish_work_order` submits the final product.  

**Constraints / Guardrails**  
- Direct tool execution steps must occur in the order: treat_core → form_core → activate_joint → shape_joint.  
- Skipping any direct tool execution step will prevent assembly.  
- Only valid tools with direct output generation (no intermediate steps) are allowed.  

**Output**  
A fully assembled product-luma unit ready for submission via `finish_work_order`.
