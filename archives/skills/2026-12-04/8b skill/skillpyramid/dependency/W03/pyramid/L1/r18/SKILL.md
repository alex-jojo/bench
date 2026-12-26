---
name: dependency-w03-r18
description: |
  Provisional Skill: Core Preparation and Joint Activation Sufficiency for Product-Solis with Direct Tool Execution
---

### Provisional Skill: Core Preparation and Joint Activation Sufficiency for Product-Solis with Direct Tool Execution

**Purpose**  
Execute core treatment, formation, tuning, and joint activation through direct tool execution to fulfill partial product-solis requirements.

**When to Use**  
When core preparation and joint activation steps are required but additional assembly, shaping, or packaging steps are pending verification.

**Inputs / Expected Context**  
- Starting stock includes calibrated fixture (`output:calibrate_bench`)  
- No prerequisites for core treatment, formation, tuning, or joint activation  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: treat_core | provides: treat_core output]  
2. [reuse skill: direct-tool-execution | when: form_core | provides: form_core output]  
3. [reuse skill: direct-tool-execution | when: tune_unit | provides: tune_unit output]  
4. [reuse skill: direct-tool-execution | when: activate_joint | provides: activate_joint output]  
5. Verify core and joint outputs via inspection  

**Verification**  
Confirm `output:treat_core`, `output:form_core`, `output:tune_unit`, and `output:activate_joint` are available in `available_outputs`.  

**Constraints / Guardrails**  
- Requires direct tool execution for core/joint steps (no prerequisites)  
- Does not fulfill product-solis acceptance rule without assembly, shaping, or packaging  
- Starting stock includes calibrated fixture (`output:calibrate_bench`)  

**Output**  
Core treatment, formation, tuning, and joint activation outputs required for partial product-solis qualification
