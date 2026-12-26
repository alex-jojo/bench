---
name: dependency-w07-r17
description: |
  Skill: Packaging Requires Calibrated Fixture
---

### Skill: Packaging Requires Calibrated Fixture  
**Purpose**  
Ensure packaging can proceed by first executing the calibrate_bench tool via direct execution to produce the calibrated fixture prerequisite.  

**When to Use**  
When package_unit is required as a deliverable and calibrate_bench must be executed to produce the calibrated fixture.  

**Inputs / Expected Context**  
- Starting stock includes treat_core and form_core outputs.  
- No prior execution of calibrate_bench.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrated fixture]  
2. Confirm **calibrated fixture** is in `available_outputs` via `inspect`.  
3. Execute `package_unit` only after verifying all prerequisites (including **calibrated fixture**) are met.  
4. Validate `package_unit` completes successfully with all required outputs.  

**Verification**  
- Check `inspect` confirms **calibrated fixture** is present.  
- Confirm `package_unit` completes without missing_processing_prerequisite errors.  

**Constraints / Guardrails**  
- **calibrate_bench** must be executed directly via `direct-tool-execution` when prerequisites are satisfied.  
- **package_unit** cannot proceed without explicit confirmation of **calibrated fixture** presence.  
- Independent operations may be reordered, but **calibrate_bench** must precede `package_unit`.  

**Output**  
- `output:package_unit` (if all prerequisites are met).  
- `calibrated fixture` output from `calibrate_bench` via direct execution.
