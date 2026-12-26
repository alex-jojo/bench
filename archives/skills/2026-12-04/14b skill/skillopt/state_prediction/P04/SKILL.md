

## Core Rule: Original State Dependency
Always use the original cell state (from the initial board) when applying transition rules, not the current state. This is critical for correct glyph behavior as specified in the system prompt.

## Core Rule: State Tracking
Maintain a persistent record of the original state of each cell throughout the task. This record must not be modified by subsequent clicks or observations.

## Simultaneous Update Enforcement
When applying multiple changes, use the original board state from before any clicks in the current step. Do not use intermediate updates as input for the same step's transformations.

## Pre-Click Validation
Always check the target cell's current value (0/1) before applying its glyph's transition rule. The same glyph may have different effects based on this value.
