---
name: dependency-cu03-cu03-r05
description: |
  Installs required component after foundational prerequisites via shared foundation
---

### Provisional Skill: Direct Installation of Required Component

**Supported Rules:**  
1. **Reuse the shared foundation** [reuse skill: install-runtime-and-glyph | when: runtime_and_glyph_required | provides: runtime_ready, glyph_ready] as mandatory prerequisite before installing required component.  
2. **Use `inspect` to confirm** that the required output (e.g., `glyph_ready`) is available before submission.  
3. **Submit immediately** once the required output is ready, regardless of other installed components (e.g., `runtime_ready`).  

**Applicability:**  
This skill applies when the required output (e.g., `glyph_ready`) is explicitly listed in the work order, and the shared foundation (runtime and glyph) is already installed via the canonical skill. It assumes that installing the required component directly is sufficient to meet the task goal, even if other components (e.g., `runtime`) are installed as part of the process.  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing additional components (e.g., `runtime`) inadvertently create conflicts or dependencies that invalidate the required output?  
- **Evidence Rules Out:** The trajectory shows that installing `runtime` first did not prevent the successful installation of `glyph_ready`, indicating no direct dependency between them in this context.  

**Preserved Alternatives:**  
- Other components (e.g., `font`, `layout`, `pdf`) may still have hidden dependencies not observed here.  
- The order of installation for unrelated components (e.g., `runtime` vs. `glyph`) may vary without affecting the outcome.  

**Observations:**  
- The trajectory successfully achieved the goal by reusing the shared foundation and installing `glyph` directly, then submitting.  
- `inspect` confirmed availability of `glyph_ready` before submission.  
- No irreversible failures occurred, and the task was accepted.  

## Workflow
1. [reuse skill: install-runtime-and-glyph | when: runtime_and_glyph_required | provides: runtime_ready, glyph_ready]
2. Use `inspect` to confirm availability of `glyph_ready` in available_outputs
3. Submit immediately upon confirmation of `glyph_ready`

## Constraints / Guardrails
- Must use the shared foundation for runtime and glyph installations
- Cannot bypass foundational prerequisite installation
- Submission is only valid when `glyph_ready` is confirmed

## Output
Provides required component (e.g., `glyph_ready`) after successful installation of foundational prerequisites
