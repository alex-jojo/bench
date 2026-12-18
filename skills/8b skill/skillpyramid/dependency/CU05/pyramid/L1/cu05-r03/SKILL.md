---
name: dependency-cu05-cu05-r03
description: |
  Installs font component directly after establishing core prerequisites
---

### Provisional Skill: Direct Component Installation for Target Output with Core Sequence  
**Supported Rules:**  
1. **Execute core-component-installation** to establish runtime, glyph, font, and text prerequisites  
2. **Install the required component directly** (e.g., `install_font`) to produce the target output (`font_ready`)  

**Observations Establish:**  
- The trajectory confirms that installing `install_font` directly produces `font_ready` after core prerequisites  
- The success of the task (`task_success`: true) validates that the required output was achieved  

**Workflow Additions:**  
[reuse skill: core-component-installation | when: "prerequisite sequence" | provides: "runtime, glyph, font, text prerequisites"]  
1. Execute core-component-installation to establish foundational components  
2. Install `install_font` to produce `font_ready`  

This skill applies when the target output is explicitly produced by a single installation tool after core prerequisites. Always verify dependencies in new contexts.
