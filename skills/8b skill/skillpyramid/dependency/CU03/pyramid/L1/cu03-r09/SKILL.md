---
name: dependency-cu03-cu03-r09
description: |
  Sequential Component Installation for PDF Readiness with Shared Prerequisites
---

### Provisional Skill: Sequential Component Installation for PDF Readiness with Shared Prerequisites  

**Supported Rules:**  
1. **Component Dependencies:** Install components in an order that progressively builds prerequisites, ensuring each step adds a new output to `available_outputs`.  
2. **Required Output Priority:** The final installation must target the required output (`pdf_ready`) to trigger submission.  
3. **Resource Management:** Monitor work units and remaining calls to avoid irreversible failures. Each installation consumes one work unit, and submission costs none.  

**Applicability:**  
- Valid for workflows requiring multiple component installations to achieve a single output (e.g., `pdf_ready`).  
- Assumes dependencies between components (e.g., `runtime_ready` enabling later steps) are inferred from the observed sequence.  

**Workflow**  
1. [reuse skill: install-runtime-and-glyph | when: runtime_and_glyph_required | provides: runtime_ready, glyph_ready]  
2. [reuse skill: install_font | when: font_required | provides: font_ready]  
3. [reuse skill: install_layout | when: layout_required | provides: layout_ready]  
4. [reuse skill: install_text | when: text_required | provides: text_ready]  
5. [reuse skill: install_pdf | when: pdf_required | provides: pdf_ready]  
6. [reuse skill: submit_installation | when: all_outputs_ready | provides: final_submission]  

**Verification**  
Confirm `pdf_ready` is in `available_outputs` and all prerequisite outputs (`runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `text_ready`) are present before submission.  

**Constraints / Guardrails**  
- Must install runtime and glyph before other components (observed dependency order)  
- Installing any component with missing prerequisites voids the image  
- Cannot be used for components that do not require these foundational elements  
- Submission is contingent on all required outputs being present  

**Output**  
Provides `pdf_ready` as the final output with foundational prerequisites handled through shared atomic operations
