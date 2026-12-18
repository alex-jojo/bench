---
name: dependency-cu11-cu11-r19
description: |
  Installs text-ready workflow via shared foundational sequence
---

### Text Installation Dependency Sequence

**Supported Rules:**  
- To achieve `text_ready`, the shared sequence of `runtime`, `glyph`, and `font` installations must occur before `text_install`  
- The sequence is validated through successful submission with minimal component dependencies  

**Applicability:**  
This workflow applies to text-ready tasks with no additional component requirements, leveraging the canonical foundational sequence  

**Workflow:**  
1. [reuse skill: install-runtime-glyph-font-sequence | when: foundational components required | provides: runtime, glyph, font readiness]  
2. [reuse skill: install_text | when: text required | provides: text_ready]  

**Verification:**  
- Confirm `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` in available_outputs  
- Validate work unit consumption (3 units for sequence + 1 unit for text = 4 total)  

**Constraints / Guardrails:**  
- Must follow exact sequence (runtime → glyph → font → text)  
- Missing any component voids the image  
- Requires 4 work units minimum  
- Cannot install components out of sequence  

**Output:**  
Available_outputs containing runtime_ready, glyph_ready, font_ready, and text_ready
