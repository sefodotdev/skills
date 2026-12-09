# T3 context and delegation contract

## Runtime truth first

Before delegating, read the T3 instructions injected into the current session and inspect the actual available tool schemas/capabilities. T3 versions and provider integrations change. This package intentionally does not hardcode a tool name, argument shape, provider instance ID, model slug, effort level, or worktree path.

Determine which of the following are actually supported now:
- T3 app-owned child threads / delegated tasks;
- provider-native subagents for the active provider;
- isolated worktree delegation;
- child-thread wait/result retrieval;
- available provider/model targets and interaction/runtime modes.

Use the mechanism T3 explicitly recommends for the active provider and task. If multiple mechanisms exist, prefer T3-managed delegation when cross-provider routing or T3 worktree isolation is needed; use provider-native subagents only when the live instructions say they are supported and suitable.

## What counts as delegation

Delegation is valid only if the runtime confirms a distinct child context/thread or provider-native subagent and returns an identifier/result.

These do **not** count:
- calling a skill in the parent conversation;
- writing a plan or TODO list;
- `manage_task` checklist/task operations;
- running a shell command in the parent's terminal;
- describing a hypothetical worker;
- opening another terminal tab without an isolated agent context.

Never claim “spawned”, “delegated”, “parallelized”, or “isolated” without runtime evidence.

## Required L-task behavior

An L task requires a dedicated planner child thread when a supported delegation mechanism is available. Its job is planning only. If the current runtime exposes no supported way to create a child context, stop before implementation and report that limitation. Do not downgrade the task or silently substitute parent-context planning.

For M tasks, delegation is selected by expected value: independent read-only research, review, or a bounded task with clear ownership. Do not create empty/no-op children to satisfy ceremony.

## Child context is isolated context

Assume a child receives only its explicit task prompt and optional role/runtime configuration, not the parent's conversation history. Include all necessary facts, decisions, repository paths, issue/spec links, constraints, acceptance criteria, verification commands, expected output, and prohibited actions.

A child handoff contract must contain:
1. Goal and why it matters.
2. Repository/worktree and branch context, confirmed by runtime.
3. Source of truth (spec, issue IDs, ADRs, files).
4. Scope and explicit non-scope.
5. Ownership boundaries and files it may change.
6. Constraints and approval boundaries.
7. Acceptance criteria.
8. Verification commands and expected evidence.
9. Required output/report format.
10. Whether it may commit or create/update tracker artifacts.

## Worktree and writer isolation

- Parallel code writers must have isolated worktrees/branches confirmed by T3.
- Give each writer non-overlapping file/component ownership.
- Do not let multiple writers modify shared tokens, routing, schema, package manifests, or common components concurrently without an explicit integration owner and sequencing plan.
- If T3's child mechanism automatically binds a worktree, use that; do not create a second shell worktree.
- If no isolated worktree is available, parallelize read-only audits/reviews only; serialize writes.
- Parent/orchestrator owns integration and final acceptance.

## Results and failure handling

For each child, capture the returned ID, provider/model if reported, worktree if reported, status, output artifact, changed files, commands run, and unresolved issues. Inspect child results and diffs; do not trust summaries alone.

If delegation fails, distinguish unsupported capability, quota, provider error, invalid arguments, permission issue, and child failure. Do not silently switch to parent execution for an L task. Safe read-only work may continue if useful, but implementation remains blocked until the planning gate is satisfied through an approved supported process.

## Human decisions in child threads

For a delegated planning task that needs user-owned decisions, preserve the interview as a blocking handoff. The child gathers facts first, then submits the entire currently answerable question frontier as one round through the live T3 pending-user-question mechanism when that mechanism is available. A pending question pauses the child; wait for it rather than treating the child's yielded output as a completed plan. Present the complete round to the user, collect the numbered answers, and answer that pending request on the same child thread so it can continue with its existing context. Use the runtime's supported pending-request tool and schema; do not invent one.

If the child runtime cannot submit a pending question, require a structured `awaiting-user` result with the whole round, recommendations, settled context, and next action. Present it to the user and pause the workflow. After the user replies, send those answers to the same child thread before asking it to continue. Do not start a replacement planner or let the parent answer on the user's behalf. Keep dependent questions for later rounds, and do not mark planning decision-complete or cross an approval gate while required user decisions remain open.

## Provider handoff

Before changing provider or context, update the durable workflow state with:
- current phase and completed gates;
- child/thread IDs and statuses;
- spec path and issue IDs;
- approval evidence;
- branch/worktree and current diff summary;
- exact next permitted action.

On resume, re-check runtime state, repository state and tracker state. Never assume a child is still running or that an earlier non-idempotent action failed. A user saying “continue” resumes the recorded phase; it does not approve a missing gate.
