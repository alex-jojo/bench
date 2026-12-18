---
name: dependency-cu05-cu05-r09
description: |
  Sequential Component Installation for PDF Readiness with Reuse
---

### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rule**: To achieve `pdf_ready`, first install core components via [reuse skill: core-component-installation | when: runtime_ready available | provides: text_ready], then install `layout` and `pdf`. This sequence ensures dependency satisfaction while reusing validated foundational workflows.  
**Applicability**: Valid for work orders requiring `pdf_ready` where starting_stock contains `runtime_ready` and no prior glyph/font/text installations.  
**Unresolved Cases**:  
- **Alternative Order**: The trajectory does not rule out installing `layout` before `text` or other permutations.  
- **Dependency Scope**: No explicit dependency links exist between components (e.g., `layout` may or may not require `text`).  
- **Work Unit Impact**: Installing components sequentially consumes work units (11 → 5 in this case), but the exact cost varies with tool selection.  
**Evidence**: The successful trajectory reuses validated base workflows while extending to final outputs.

### Base Component Installation (Reused)
[reuse skill: core-component-installation | when: runtime_ready available | provides: text_ready]

### Extended Workflow
1. Execute [reuse skill: core-component-installation | when: runtime_ready available | provides: text_ready] to achieve `text_ready`  
2. Install `layout` to satisfy intermediate dependencies  
3. Install `pdf` to produce final output  

### Verification
Check that `text_ready`, `layout_ready`, and `pdf_ready` appear in `available_outputs` sequentially after base workflow completion.

### Constraints / Guardrails
- Must use [reuse skill: core-component-installation] for foundational components  
- Must install `layout` before `pdf`  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  
- Cannot modify or bypass core-component-installation workflow
