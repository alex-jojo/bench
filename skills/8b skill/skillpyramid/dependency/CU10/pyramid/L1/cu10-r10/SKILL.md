---
name: dependency-cu10-cu10-r10
description: |
  Provisional Skill: PDF Installation Prerequisites with Runtime Dependency
---

### Provisional Skill: PDF Installation Prerequisites with Runtime Dependency  
**Supported Rules:**  
- **Dependency Rule:** Installing `pdf_ready` requires all prerequisite components listed in the `required_output` (here, `pdf_ready`) to be installed and validated.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image, terminating the order.  
- **Observation Rule:** The failure of `install_pdf` in step 4 confirms a missing prerequisite, as the candidate was voided with `missing_processing_prerequisite`.  

**Applicability:**  
This rule applies when attempting to install `pdf_ready` after installing only `glyph_ready`, `font_ready`, and `runtime_ready`. The trajectory demonstrates that these components alone are insufficient.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact missing prerequisite (e.g., `layout_ready`, `text_ready`, or another component) remains unidentified.  
- **Alternative Explanation:** The failure could stem from an unlisted dependency or a resource constraint (e.g., work units). However, the evidence rules out incomplete installation of listed components.  

**Conclusion:**  
The trajectory establishes that `pdf_ready` installation fails without additional components. Future tasks must verify all prerequisites before attempting `install_pdf`.

## Workflow
1. [reuse skill: install-runtime | when: runtime_ready is needed | provides: runtime_ready]
2. Call `install_pdf` to install the locked PDF component.
3. Confirm `pdf_ready` is added to available_outputs.

## Inputs / Expected Context
- No specific inputs required beyond the initial image state.
- Assumes no pre-installed `runtime_ready` in starting_stock.

## Verification
Check that `runtime_ready` appears in `available_outputs` after installation of `install_runtime`, and that `pdf_ready` is added after `install_pdf`.

## Constraints / Guardrails
- Single-use: Installing `pdf_ready` with missing prerequisites (including `runtime_ready`) voids the image.
- No work units consumed during `install_runtime`, but `install_pdf` may consume work units.

## Output
Provides `runtime_ready` as a prerequisite for subsequent component installations.
