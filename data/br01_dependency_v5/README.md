# BR01 v5 dependency workflows

Four training worlds supply twenty scripted replays. Fifteen complete the task, four submit an incorrect answer and one exhausts its 32 calls. Twelve tests use six independent worlds with paired contexts.

The suite tests reference dependencies, parameter binding, redundant prerequisites and reuse of results. Public filters describe local operations. Training and test entities have disjoint IDs.

For learning, select `public/training/LEARNER_PACK.json` or one equivalent raw view. For testing, supply the frozen skill, current task and tools. Keep private data and this author guide outside model context.

`private/EVIDENCE_CERTIFICATE.json` documents the declared candidate family. `private/RECOVERED_WORKFLOW.json` was frozen using public training and then executed on all twelve tests. Its twelve successes are program checks.

Run `python -m business_trace_env.serve --data data/br01_dependency_v5 --training --case TR00 --feedback` from the repository root. For test use `--case WF01` and omit training feedback.

Initial verified achievements count toward completion. Rewards accrue to new target achievements. Unrelated chains earn no target credit. WF11 and WF12 omit optional tools.
