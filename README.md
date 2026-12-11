# workspace-system

![Claude Code](https://img.shields.io/badge/Claude_Code-agent_workspace-d97757)
![ICM](https://img.shields.io/badge/method-ICM-4a6fa5)
![Python](https://img.shields.io/badge/tools-Python_3-3776ab)
![No dependencies](https://img.shields.io/badge/dependencies-none-success)

How I organize every project so that an AI agent (Claude Code, mostly) can open any folder cold
and know what it is, what to read, what to do and how to check it, without being told.
This repo has the parts and the checks, with the private material taken out.

It runs across about 17 project folders and a memory hub of 9 partitions and around 100 memories
(counted 2026-12-08 with the tools in this repo; see [metrics](docs/wiki/06-metrics.md)).

## The four layers

```mermaid
flowchart TB
  G["Global rules<br/>~/.claude/CLAUDE.md"] --> H["Memory hub<br/>~/.claude/hub/&lt;project&gt;/"]
  G --> M["Project map<br/>&lt;project&gt;/AGENTS.md"]
  M --> C["Folder contract<br/>&lt;folder&gt;/CONTEXT.md"]
  M --> D["Repo docs<br/>wiki, walkthrough, worklog"]
```

| Layer | File | Answers |
|---|---|---|
| Global rules | [`global/CLAUDE.md`](global/CLAUDE.md) | How to work anywhere: where memory lives, one chat per project, keep maps true, how to report |
| Memory hub | [`hub-example/`](hub-example/MEMORY.md) | What was decided and learned, partitioned by project so one project's facts never leak into another |
| Project map | [`templates/project/AGENTS.md`](templates/project/AGENTS.md) | What is in this project, where, and the hard rules. Under 60 lines |
| Folder contract | [`templates/workspace/CONTEXT.md`](templates/workspace/CONTEXT.md) | For one step: Inputs, Process, Outputs, Check |
| Repo docs | [`templates/project/docs/`](templates/project/docs/) | Six-page wiki, a build-from-zero walkthrough, a monthly worklog |

## The tools

All plain Python 3, standard library only.

| Tool | Does |
|---|---|
| [`tools/check_maps.py`](tools/check_maps.py) | Finds every `AGENTS.md` and `CONTEXT.md` under a folder; reports broken links, paths that no longer exist, a missing `CLAUDE.md`, maps over 60 lines, contracts missing a section. Exit 1 on errors |
| [`tools/hub_check.py`](tools/hub_check.py) | Checks a memory hub: router lists every partition, every memory is indexed, every index line resolves, front matter is complete |
| [`tools/new_project.py`](tools/new_project.py) | Starts a project with the full doc set on day one. Never overwrites |

```powershell
py -3 tools/new_project.py ..\my-project --name "My project" --description "What it is, in one line."
py -3 tools/check_maps.py ..\my-project
py -3 tools/hub_check.py $HOME\.claude\hub
```

The first run of `check_maps.py` across my own folders found a project map with no `CLAUDE.md`
beside it and paths named in maps that were no longer on disk. Maps drift quietly; a script
finds it in a second.

## Example

[`examples/print-pipeline/`](examples/print-pipeline/AGENTS.md) is a two-step workspace cut down
from my resin printing setup: a map, two step folders with contracts, and a log.

## Start here

- [Walkthrough](docs/walkthrough.md): set the whole thing up from nothing, with a check after each step.
- [Wiki](docs/wiki/README.md): why it is shaped this way, what went wrong, and the numbers.

## Credit

The folder-contract idea (numbered steps, `CONTEXT.md` with inputs and a check, the "walk test")
comes from **Interpretable Context Methodology** by Van Clief and McDermott
([paper](https://arxiv.org/abs/2603.16021)), and Jake Van Clief's MIT-licensed
[icm-architect](https://github.com/RinDig/icm-architect) skill, which I use to build and
restructure workspaces. This repo does not copy that skill; install it from its own repo. The
memory hub, the global rules, the repo docs standard and the three tools are mine, built with
Claude Code.

Related: [homelab](https://github.com/odinn-alt/homelab) and
[local-ai-stack](https://github.com/odinn-alt/local-ai-stack) follow this method.

## License

Code, scripts and config: [MIT](LICENSE). Written docs: [CC BY 4.0](LICENSE-docs).
