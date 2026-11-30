# Upstream dependencies and mail integration

## Pinned versions

- [Trace2Skill](https://github.com/Qwen-Applications/Trace2Skill) at `3d0b52a140f002a512930252b613c49048f7d5ac`, checked out at `baselines/upstream/Trace2Skill/`.
- [SkillPyramid](https://github.com/xiongyuaay/skill_pyramid) at `a0284bda729284c843f0caaba412bfca2d445947`, checked out at `baselines/upstream/skill_pyramid/`.

Git records both revisions as submodule pins. `.gitmodules` records the official URLs. Server mirror settings are local.

```sh
git submodule update --init -- baselines/upstream/Trace2Skill baselines/upstream/skill_pyramid
git submodule status
```

These benchmarks use the pinned source trees in `baselines/upstream/`. The original server used a sparse Trace2Skill checkout that omitted its spreadsheet datasets.

## Mail Trace2Skill

The shared `trace2skill` condition calls the pinned Combined evolver. Each instance supplies ten successful and ten failed trajectories to their respective analyzers. The classifier evaluates twelve held-out emails using the frozen skill and its reference files. [Mail guide](../tasks/boolean/email-priority/README.md)

## Runtime

Mail calls the upstream evolver directly. Install its adapter requirements from `experiments/skill_experiments/requirements-trace-adapter.txt`. SkillPyramid requires Python 3.11 or later and the dependencies in its `pyproject.toml`. The original server used its `cll` environment.

Each test email gets one independent classification call. Skill extraction and construction calls are recorded separately. Keep generated skills, raw responses and results in experiment storage. See the [root guide](../README.md) for offline verification.
