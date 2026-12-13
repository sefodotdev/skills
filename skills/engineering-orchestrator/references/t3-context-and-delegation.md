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

## Runtime mode and authorization

For each child, choose its effective runtime mode before dispatch and record that mode with its authorization basis. Use the live runtime's supported modes; do not assume a mode exists from another provider or session.

- Propagate a previously authorized mode only when the user's authorization covers this child and its assigned operations, worktree/resources, and scope. Authorization for a task does not by itself authorize broader filesystem access, external side effects, or a more permissive mode.
- When that authorization does not cover the child or its requested operations, choose the least-privileged supported mode that fits the authorized work. For read-only work, use a supported read-only mode; if none exists, use the least-privileged available mode and constrain the task to inspection. Do not enable edits or broader access without authorization.
- Record the effective mode and a concise basis, such as the user's explicit approval for edits within the assigned isolated worktree, or the absence of edit authorization for a read-only audit.
- If a runtime prompt blocks work that the user has already authorized, report what the prompt blocks and what action is needed. Do not silently change modes, retry with broader access, or characterize the prompt as approved.
- Runtime-mode selection does not satisfy or bypass T3 tool-level approval requirements. If a T3 tool requires approval, that approval remains required even when the user authorized the underlying task and the selected runtime mode permits it.

Examples:

| Child assignment | Effective mode selection | Authorization basis to record |
|---|---|---|
| A child is authorized to edit specified files in its isolated worktree. | Select the least-privileged supported mode that permits those edits, such as `auto-accept-edits` only when the live runtime supports it and the authorization covers those edits. | The user's explicit authorization for the listed edits in that worktree; note any excluded operations such as push or deployment. |
| A child is assigned a read-only audit, or edit authorization is absent. | Select a supported read-only mode; if unavailable, select the least-privileged supported mode and keep the assignment read-only (for an editing-capable dispatch, require approval before edits). | The read-only assignment, or that no authorization for edits was provided. |
| A runtime prompt stops an authorized child from proceeding. | Keep the selected mode; do not escalate it to dismiss the prompt. | Record the blocked operation, the prompt/action needed, and that the task authorization does not replace the pending T3 approval. |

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
