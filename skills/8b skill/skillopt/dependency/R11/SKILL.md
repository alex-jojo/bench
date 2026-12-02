

## Follow prerequisite order
Execute operations in dependency order: load dictionaries before indexing, expand groups before aggregating, and map lines before publishing.

## Expand outermost groups first
Expand the outermost remaining groups to ensure prerequisites are met before performing dependent operations.

Always inspect available outputs first to identify missing required outputs and their corresponding tools.

Verify that all prerequisites for a tool are met (e.g., required outputs exist) before applying it.
