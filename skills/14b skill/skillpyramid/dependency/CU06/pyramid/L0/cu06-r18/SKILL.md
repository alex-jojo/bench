---
name: dependency-cu06-cu06-r18
description: |
  Provisional Skill: Screen Installation Dependency
---

### Provisional Skill: Screen Installation Dependency

**Supported Rules:**
- The `screen_ready` output **requires direct installation** of the Screen component via `install_screen`. No other component (e.g., Font, Glyph, PDF) installation contributes to `screen_ready`.
- Installing components with unmet prerequisites (e.g., `install_pdf` in this case) **voids the image** and ends the order, regardless of the target output.

**Applicability:**
- Observed steps confirm that installing unrelated components (Glyph, Font) does not progress toward `screen_ready`.
- The failure of `install_pdf` demonstrates that prerequisites for any component must be satisfied before installation, but this does not imply dependencies between unrelated components.

**Unresolved Cases:**
- Whether `install_screen` itself has prerequisites (e.g., requiring `runtime_ready` or others) is untested in this trajectory. The starting stock included `runtime_ready`, but no attempt was made to install Screen.

**Preserved Alternatives:**
- The possibility that `screen_ready` might depend on other components (e.g., `runtime_ready`) remains unresolved, as `install_screen` was never attempted.
