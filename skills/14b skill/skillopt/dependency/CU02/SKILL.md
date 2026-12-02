

## Core Installation Sequence
Always install Runtime first as it enables subsequent component installations. Follow this dependency hierarchy: Runtime → Glyph → Font → Text → Layout → Target Component. Foundational components must be installed before specialized components that depend on them.

## Inspection Protocol
Use the `inspect` tool before installing any components to verify:
1. Which outputs are already available
2. What prerequisites are needed for the required output
3. Whether any previously installed components are irrelevant to the target

## Prerequisite Validation
Before installing any component, confirm that all its prerequisites are already satisfied. If a component's installation depends on another output, ensure that output is available in `available_outputs` before proceeding.

## Direct Target Installation
Prioritize installing the component that directly produces the `required_output`. Only install additional components if they are explicitly required as prerequisites for the target component.
