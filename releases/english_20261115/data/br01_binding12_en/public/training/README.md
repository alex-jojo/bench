# Training input

This directory contains twenty synthetic episodes executed by author scripts in the deterministic tool environment. They contain no model-generated trajectories or invented reasoning.

Use LEARNER_PACK.json. It stores the shared tools, rules and protocol once. Each episode retains its full initial task, actions, original observations, process scores and outcome. The pack reconstructs trajectories.jsonl losslessly. Choose one representation per request. TRAJECTORIES_20_FULL.md provides an expanded view for readers.

Test questions, private worlds, answers, dependency graphs, candidate certificates and reference programs are outside the training input.
