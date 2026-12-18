---
name: dependency-cu09-cu09-r18
description: |
  Ensures prerequisites for screen installation are validated before attempting installation, delegating to a shared atomic skill.
---

### Provisional Skill: Screen Installation Dependency  
**Supported Rules:**  
- **Installation Prerequisite:** The `install_screen` tool requires specific components to be installed prior to execution, which are not explicitly listed in the trajectory.  
- **Failure Condition:** Installing `screen_ready` without meeting its prerequisites voids the image and ends the order, as observed in this case.  

**Observations Established:**  
- The trajectory demonstrates that `install_screen` failed due to a **missing_processing_prerequisite**, confirming that prerequisites exist but are not explicitly defined in the provided tools.  
- The available outputs before failure included `font_ready`, `glyph_ready`, and `runtime_ready`, but these were insufficient for `screen_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite for `install_screen` (e.g., `layout_ready`, `text_ready`, or another component) remains undetermined.  
- **Evidence Rules Out:** The failure was not due to resource exhaustion (work units remained at 8) or incorrect tool usage (the action format was valid).  

**Alternative Explanations:**  
- The prerequisite might involve an implicit dependency (e.g., `layout_ready` or `text_ready`) not installed in the trajectory.  
- The failure could stem from a missing component in the starting stock or an unlisted dependency in the tool’s rules.  

**Applicability:** This skill applies to any instance where `install_screen` is used, requiring verification of prerequisites before installation. A single example (this trajectory) cannot confirm or deny all possible dependencies.

[reuse skill: validate-component-prerequisites | when: installing screen_ready | provides: prerequisite validation before installation]

**Workflow**  
1. [reuse skill: validate-component-prerequisites | when: installing screen_ready | provides: prerequisite validation before installation]  
2. If prerequisites are met, proceed with `install_screen`.  
3. If prerequisites are missing, void the image and end the order to prevent irreversible failures.  

**Verification**  
Check that `validate-component-prerequisites` confirms all required components are present in `available_outputs` before attempting `install_screen`.  

**Constraints / Guardrails**  
- Must delegate to `validate-component-prerequisites` before any screen installation attempt.  
- Cannot validate implicit or unlisted dependencies; prerequisites must be explicitly defined in the reused skill.  
- Ensures consistency with atomic prerequisite validation across all installation workflows.  

**Output**  
- Confirms prerequisite availability for `screen_ready` or voids the image if dependencies are missing.
