---
name: dependency-cu02-cu02-r04
description: |
  Skill: Font Installation and Submission Protocol
---

### Skill: Font Installation and Submission Protocol  
**Supported Rules:**  
1. **Install Required Component First:** Install the `font_ready` component directly if it is the sole required output, as it is explicitly listed in the task.  
2. **Submit Immediately After Completion:** Once the required output (`font_ready`) is achieved, use `submit_installation` to finalize the task. Delaying submission may result in failure due to unmet prerequisites (e.g., missing dependencies for subsequent steps).  
3. **Avoid Unnecessary Installations:** Installing unrelated components (e.g., `pdf_ready`, `text_ready`) risks voiding the image if their prerequisites are unmet, as seen in the trajectory.  

**Applicability:**  
- Valid for tasks where the required output is a single component (e.g., `font_ready`).  
- Applicable when starting_stock includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- The trajectory’s failure may stem from an untested assumption that `submit_installation` requires additional prerequisites (e.g., all components in `available_outputs` must be installed). However, the task explicitly required only `font_ready`, so submission should suffice.  

**Evidence Rules Out:**  
- Installing non-essential components (e.g., `pdf_ready`) after the required output is complete can trigger irreversible failures.  

**Preserved Alternatives:**  
- The task might have succeeded if `submit_installation` was called immediately after `install_font`, bypassing unnecessary steps.  
- The failure could also result from a system-specific prerequisite for submission not documented in the context.
