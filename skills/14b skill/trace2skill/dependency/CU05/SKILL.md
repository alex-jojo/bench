# Complete skill directory

## File SKILL.md

---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference Materials
- [Dependency Chain Details](references/dependency-chain.md): Full component interdependency matrix and installation order rationale


## Dependency Chain Installation Order
Install foundational components first: Runtime → Glyph → Font → Text → Layout → PDF → Export. This sequence ensures prerequisites are met without voiding the image.


## Key Strategies
### Install Prerequisite Components First
Prioritize foundational components like Runtime and Glyph before dependent components such as Font to ensure successful installation without voiding the image.

### Verify Output Availability After Each Step
Check available_outputs after every installation to confirm progress and avoid redundant or invalid actions.

### Submit Immediately When Required Output Is Ready
End the task as soon as the target output is achieved to minimize resource use and avoid unnecessary steps.


## Minimalist Workflow
Only install components explicitly required for the target output. Avoid unnecessary installations like Export or PDF unless they are prerequisites for required outputs.

## Submission Timing
Submit the work order immediately after the final required output is ready. Delayed submissions waste work units and increase risk of image voiding through redundant actions.

## Sequential Planning for Resource Conservation
Plan installations in logical layers (system → utility → application) to avoid redundant work units. Check available_outputs before installing to confirm prerequisites are satisfied.

## Final Output Verification
Before submission, explicitly verify required outputs (e.g., `export_ready`) are in available_outputs. Use `inspect` if uncertain about readiness.


## File references/dependency-chain.md

---
name: dependency-chain
description: Component installation order and interdependencies
---

# Component Installation Dependency Chain

## Critical Installation Sequence
Install components in this order to satisfy prerequisites:

1. **Runtime** (base system execution environment)
2. **Glyph** (character rendering foundation)
3. **Font** (typeface processing)
4. **Text** (text layout engine)
5. **Layout** (page structure management)
6. **PDF** (document export engine)
7. **Export** (final output generation)

## Why This Order Matters
- Runtime is required for all subsequent components
- Glyph provides base rendering capabilities for Font/Text
- Layout depends on Text for content arrangement
- PDF requires Layout for page structure
- Export depends on PDF for final output

## Validation Checkpoints
After each installation, verify the output is in available_outputs before proceeding. Use `inspect` if uncertain about readiness.

## Target-Focused Prioritization
For layout_ready, prioritize: runtime_ready → glyph_ready → font_ready → text_ready → layout_ready

## Resource Conservation
Allocate work units to minimal necessary steps. Avoid installing components with no path to required_output.

