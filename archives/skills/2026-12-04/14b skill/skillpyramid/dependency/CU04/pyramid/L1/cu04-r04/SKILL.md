---
name: dependency-cu04-cu04-r04
description: |
  Provisional Skill: Font Installation Dependency Check using shared process
---

### Provisional Skill: Font Installation Dependency Check

**Supported Rules:**
- **Font installation** (`install_font`) succeeds when `runtime_ready` is present (already in starting_stock). No other prerequisites are required for `font_ready` based on observed steps.
- **Submission** should occur immediately after achieving `font_ready` (Step 2), as the required output is met. Continuing with unrelated installations (e.g., `install_text`, `install_pdf`) risks voiding the image due to untested dependencies.

**Applicability:**
- If `runtime_ready` is present, install `font` directly. Submit after `font_ready` is confirmed. Avoid installing unrelated components unless they are prerequisites for the required output.

**Unresolved Cases:**
- The failure of `install_pdf` (Step 4) suggests untested dependencies for PDF, but this does not affect the Font installation task. No evidence links `font_ready` to other components beyond `runtime_ready`.

[reuse skill: dependency-chain-installation-process | when: font installation with runtime_ready | provides: prerequisite validation and submission workflow]

**Rewritten Workflow:**
1. Use `inspect` to confirm `runtime_ready` is present in starting_stock.
2. Execute [reuse skill: dependency-chain-installation-process] to install `font` and validate prerequisites.
3. Submit via `submit_installation` when `font_ready` is confirmed.

**Verification:**
- Confirm `episode_completed_operations` includes `install_font` and `submit_installation`.
- Ensure no unrelated components were installed during the process.

**Constraints / Guardrails:**
- Never install components without verifying prerequisites through [reuse skill: dependency-chain-installation-process].
- Submit only when `font_ready` is explicitly available.
- Avoid redundant installations by reusing completed outputs from the shared process.
