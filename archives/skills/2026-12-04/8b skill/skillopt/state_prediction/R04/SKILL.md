

## Core Strategy
Use inspection_pairs to identify track targets, verify current state before each button press, and apply buttons iteratively to achieve incremental map modifications.

Only add tracks that are explicitly present in the goal configuration. Remove any tracks not present in the goal configuration after each action.

## Goal Alignment Check
Always verify if a track exists in the goal before adding/removing it. If the track is not in the goal, avoid modifying it unless explicitly required by the task.

## State Evaluation Rule
Before pressing a button, analyze the current track configuration to determine if the action will move closer to the goal. Consider connectivity patterns and existing tracks.
