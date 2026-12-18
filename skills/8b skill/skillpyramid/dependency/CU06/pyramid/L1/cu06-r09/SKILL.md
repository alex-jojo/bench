---
name: dependency-cu06-cu06-r09
description: |
  Provisional Skill: PDF Readiness via Sequential Component Installation
---

### Provisional Skill: PDF Readiness via Sequential Component Installation

**Purpose**  
Achieve `pdf_ready` by leveraging the sequential-component-installation skill to install required components in the correct dependency order.

**When to Use**  
When the target output is `pdf_ready` and the starting stock is empty. Use this skill to ensure all prerequisite components are installed before achieving `pdf_ready`.

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components  

**Workflow**  
[reuse skill: sequential-component-installation | when: pdf_required | provides: pdf_ready]  

**Verification**  
Confirm `available_outputs` contains `pdf_ready` before proceeding to the target component. Ensure all prerequisite components (runtime, glyph, font, text, layout) are installed in sequence.

**Constraints / Guardrails**  
- Installing a component with missing prerequisites voids the image.  
- The sequential-component-installation skill must be used to maintain dependency chain integrity.  
- This skill assumes all required components for `pdf_ready` are included in the installation sequence.  

**Output**  
A fully installed dependency chain up to `pdf_ready` ready for target-specific workflows.
