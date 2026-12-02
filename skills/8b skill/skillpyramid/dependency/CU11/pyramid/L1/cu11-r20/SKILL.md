---
name: dependency-cu11-cu11-r20
description: |
  Skill: Text Installation Completion with Runtime Prerequisite
---

### Skill: Text Installation Completion  
**Supported Rules:**  
1. **Required Output Priority:** Install only components necessary to achieve the required output (`text_ready`). Once `text_ready` is produced, submission is valid.  
2. **Dependency Check:** Installing non-essential components (e.g., `screen`) after required outputs are met voids the image and fails the task.  
3. **Resource Management:** Submit when all requested outputs are ready to avoid unnecessary installation attempts.  

**Applicability:**  
- Valid for work orders requiring a single output (e.g., `text_ready`).  
- Applicable when starting_stock includes prerequisites (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing `screen` have been a prerequisite for `text_ready` in alternate scenarios?  
- **Evidence Rules Out:** The failure confirms that installing non-essential components after achieving the required output invalidates the image.  

**Observations:**  
- `text_ready` was achieved in Step 3, with `font_ready`, `glyph_ready`, and `runtime_ready` available.  
- Step 4’s attempt to install `screen` triggered a void, ending the task.  
- Submission was not executed, leading to a failed outcome despite meeting the required output.  

## Workflow
1. [reuse skill: install-runtime | when: installing prerequisites | provides: runtime_ready]  
2. Inspect `available_outputs` to confirm `runtime_ready` is present.  
3. Install `font_ready` and `glyph_ready` as prerequisites for `text_ready`.  
4. Proceed to install `text_ready` once prerequisites are met.  
5. Submit when all requested outputs are ready.  

## Verification
Check that `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready` appear in `available_outputs` before submission.  

## Constraints / Guardrails
- **Single-Use:** Installing `runtime_ready` when it is already present or with missing prerequisites voids the image.  
- **Prerequisite Enforcement:** `runtime_ready` must be installed before `font_ready`, `glyph_ready`, or `text_ready` to avoid irreversible failures.  
- **No Overlap:** This skill strictly delegates `runtime_ready` installation to `install-runtime` and does not reimplement it.  
- **No Non-Essential Components:** Installing components beyond `text_ready` prerequisites (e.g., `screen`) voids the image.
