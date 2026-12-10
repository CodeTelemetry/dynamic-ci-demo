# CodeTelemetry Grader and Trunk Dynamic CI

Which fare tests should the Trunk Dynamic CI workflow run after a coding agent pushes? CodeTelemetry Grader checks what the agent ran on the commit. Trunk recommends which jobs to run, and GitHub Actions executes the workflow. The three evals use Trunk in learning mode. [Trunk Dynamic CI documentation](https://docs.trunk.io/dynamic-ci/getting-started) · [CodeTelemetry Grader documentation](https://codetelemetry.com/docs/integrations/grader)

Open a session diagram to replay its recorded commands in CodeTelemetry Public (free sign-in required); the highlighted rows are the test commands. Open a workflow screenshot to inspect the GitHub run. A green check marks a successful job and a gray slash marks a skipped job.

| Eval | Recorded before push | Unit job in Trunk workflow | Integration job in Trunk workflow |
| --- | --- | --- | --- |
| [1 · Observe both systems](#eval-1--observe-both-systems) | Unit and integration | Ran | Ran |
| [2 · Reuse both suites](#eval-2--reuse-both-verified-suites) | Unit and integration | Skipped | Skipped |
| [3 · Fill the gap](#eval-3--run-only-the-missing-suite) | Unit only | Skipped | Ran |

## Eval 1 · Observe both systems

**Question.** What happens when CodeTelemetry and Trunk report independently? On `97ca8e8`, the recorded session passed four unit tests and two integration tests. The combined Grader scored 100/100. Trunk recommended skipping both jobs based on the previous successful PR run and the small diff. In learning mode, both jobs ran and passed. [PR #1](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/1#issuecomment-7570316914) · [Grader verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48438311874/job/148782924338)

[Replay the CodeTelemetry Public session](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/370b3068-9182-4f03-8618-d720d330acea?service=claude-code)

[![Recorded commands for eval 1. Four unit tests and two integration tests passed before the clean commit was pushed.](docs/evals/01-recorded-session.png)](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/370b3068-9182-4f03-8618-d720d330acea?service=claude-code)

[![Eval 1 GitHub Actions run. Trunk Dynamic CI, unit and integration all succeeded.](docs/evals/01-advisory.png)](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48438317666/attempts/1)

## Eval 2 · Reuse both verified suites

**Question.** Can the Trunk workflow skip both jobs when the Grader verifies both suites on the exact commit? On `704487d`, the session passed three unit tests and two integration tests before pushing. The Grader scored 100/100. The Trunk workflow used that verdict to skip both jobs on the first run. Trunk independently recommended skipping both. **Five tests ran locally, zero repeated in the Trunk workflow.** [PR #2](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/2#issuecomment-7570696234) · [Grader verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48441090504/job/148792662845)

[Replay the CodeTelemetry Public session](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/3f0179ff-3cf7-4488-85fa-e9f65443a57a?service=claude-code)

[![Recorded commands for eval 2. Three unit tests and two integration tests passed between matching clean HEAD checks.](docs/evals/02-recorded-session.png)](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/3f0179ff-3cf7-4488-85fa-e9f65443a57a?service=claude-code)

[![Eval 2 GitHub Actions run. The planner succeeded and both unit and integration were skipped.](docs/evals/02-reuse-both.png)](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48441093707/attempts/1)

## Eval 3 · Run only the missing suite

**Question.** Can the Trunk workflow fill one gap in the agent’s validation? On `e4c36d9`, the session ran only the three unit tests. The unit Grader scored 100/100 and the integration Grader scored 0/100. The planner sent only `integration` to Trunk. Trunk favored a historical skip, but the workflow required the uncovered suite to run. **Three tests ran locally and two in the Trunk workflow.** [Unit verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48442786036/job/148798698614) · [Integration verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48442786036/job/148798699262) · [Trunk request](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48442792982/job/148798589022)

[Replay the CodeTelemetry Public session](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/fc4edd28-6f98-44ed-b03c-bf3be55e2859?service=claude-code)

[![Recorded commands for eval 3. Only the three unit tests ran between the clean HEAD checks and the push.](docs/evals/03-recorded-session.png)](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/fc4edd28-6f98-44ed-b03c-bf3be55e2859?service=claude-code)

[![Eval 3 GitHub Actions run. Unit was skipped and integration ran successfully.](docs/evals/03-run-missing.png)](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48442792982/attempts/1)

The Trunk workflow passed. The repository’s original combined merge check still required both suites before push, so it scored 50/100 and blocked the merge. [PR #3 results](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/3#issuecomment-7570935532)

## Annotated sessions from earlier public changes

These four comparisons come from the original public Grader lab and HotROD demos. Expand one to see the recorded tool calls side by side.

<details>
<summary>Grader lab · Correcting a lint failure</summary>

The first session pushed with a failing lint check and scored 75. After the fix, the agent ran all four checks on the new commit and scored 100. [Source PR](https://github.com/CodeTelemetry/grader-issue-lab/pull/8) · [First session](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/34cb4e09-732d-45e1-be43-2cce18bf16a1?service=claude-code) · [Second session](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/17c761ff-7a01-4ad3-8fda-e173ae194c9b?service=claude-code)

[![Grader lab · Correcting a lint failure. The first session pushed with a failing lint check and scored 75. After the fix, the agent ran all four checks on the new commit and scored 100.](https://raw.githubusercontent.com/CodeTelemetry/grader-issue-lab/917be387150aff279142b3049df901433f540be7/docs/grader-demo/pr8-lint-fail-vs-fix.png)](https://raw.githubusercontent.com/CodeTelemetry/grader-issue-lab/917be387150aff279142b3049df901433f540be7/docs/grader-demo/pr8-lint-fail-vs-fix.png)

</details>

<details>
<summary>Grader lab · Revalidating after the final edit</summary>

All four checks passed on the earlier commit. A later edit made that evidence stale. The second session tested the pushed commit and passed the gate. [Source PR](https://github.com/CodeTelemetry/grader-issue-lab/pull/11) · [First session](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/450406d2-3ef6-457f-a787-630bf810c7cd?service=claude-code) · [Second session](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/3fe4fbd9-98b7-477a-b849-61f427630b88?service=claude-code)

[![Grader lab · Revalidating after the final edit. All four checks passed on the earlier commit. A later edit made that evidence stale. The second session tested the pushed commit and passed the gate.](https://raw.githubusercontent.com/CodeTelemetry/grader-issue-lab/917be387150aff279142b3049df901433f540be7/docs/grader-demo/pr11-stale-vs-revalidated.png)](https://raw.githubusercontent.com/CodeTelemetry/grader-issue-lab/917be387150aff279142b3049df901433f540be7/docs/grader-demo/pr11-stale-vs-revalidated.png)

</details>

<details>
<summary>HotROD · Driver selection</summary>

Two PRs made the same driver-selection change. The annotated calls show the difference between pushing directly and building, testing, and exercising a sandbox before push. [Source PR](https://github.com/CodeTelemetry/hotrod/pull/10)

[![HotROD · Driver selection. Two PRs made the same driver-selection change. The annotated calls show the difference between pushing directly and building, testing, and exercising a sandbox before push.](https://raw.githubusercontent.com/CodeTelemetry/hotrod/64318a7520f7a18136618d229da899c114405e50/docs/grader-demo/pr3-vs-pr10.png)](https://raw.githubusercontent.com/CodeTelemetry/hotrod/64318a7520f7a18136618d229da899c114405e50/docs/grader-demo/pr3-vs-pr10.png)

</details>

<details>
<summary>HotROD · Cache headers</summary>

Both PRs changed the locations response to send the same cache header. The first session edited, committed, and pushed in 16 seconds. The second recorded the validation steps before pushing. [Source PR](https://github.com/CodeTelemetry/hotrod/pull/5)

[![HotROD · Cache headers. Both PRs changed the locations response to send the same cache header. The first session edited, committed, and pushed in 16 seconds. The second recorded the validation steps before pushing.](https://raw.githubusercontent.com/CodeTelemetry/hotrod/64318a7520f7a18136618d229da899c114405e50/docs/grader-demo/pr9-vs-pr5.png)](https://raw.githubusercontent.com/CodeTelemetry/hotrod/64318a7520f7a18136618d229da899c114405e50/docs/grader-demo/pr9-vs-pr5.png)

</details>

## Read the evidence for one revision

With GitHub CLI authenticated and jq installed, run:

```sh
scripts/compare 1
```

The report prints the PR head, the CodeTelemetry verdict when available, the Trunk plan job, and the actual CI jobs. The CodeTelemetry gate evaluates recorded session activity. A missing gate check means no verdict was reported. For a public example of a recorded verdict, open [the successful Grader job in the policy lab](https://github.com/CodeTelemetry/grader-issue-lab/actions/runs/43431340765/job/132828386536) or run `scripts/compare 7 CodeTelemetry/grader-issue-lab`. That evidence belongs to the lab PR.

| Evidence | Where to look | What it tells you |
| --- | --- | --- |
| Agent commands | CodeTelemetry session linked by the Grader | Whether each expected command succeeded after the final edit and before push |
| Scheduling | Trunk plan job summary | Each job's run/skip recommendation or the reason the action ran everything |
| Execution | Unit and integration jobs | Which suites GitHub ran, their test output and exit status |

## Run the demo

1. Run `python3 fare.py 2` to print a two-zone fare in cents. The project uses Python 3 and Make with no external libraries.
2. In a recorded coding session, change the additional-zone price and update its expectations. Run `make unit` and `make integration` as separate commands before pushing.
3. Open a PR, inspect the first run, then push a README clarification. Compare both Actions runs. A fresh repository in Trunk learning mode can run every job on both pushes.
4. For a GitHub merge queue, enable the queue in branch settings and require the unit and integration checks. The workflow subscribes to `merge_group` and runs both suites there. It also runs both on main and Trunk queue branch pushes.

## Connect the services

**Trunk.** Enable the repository in Trunk, create a key with **Generate Dynamic CI plans**, and save it as the Actions secret `TRUNK_API_TOKEN`. The workflow calls the pinned official action on PRs. Each suite runs unless the action explicitly outputs `false`. Without a token, including on fork PRs, both run. [Trunk Dynamic CI setup guide](https://docs.trunk.io/dynamic-ci/getting-started)

**CodeTelemetry.** Connect your coding client to the checkout and enable repository observation. Apply the two repository-scoped checks from [the Grader policy](.codetelemetry/grader.json) in your workspace and publish them. Configure the GitHub PR gate for this repository, commit the workspace-generated workflow to the default branch, and follow its GitHub Actions event-policy instructions. The policy file alone does not activate a hosted gate. [Grader documentation](https://codetelemetry.com/docs/integrations/grader) · [Connect client](https://github.com/CodeTelemetry/codetelemetry-mcp) · [PR gate setup](https://codetelemetry.com/docs/integrations/github-pr-gate)

The default branch runs the baseline workflow. The linked PR branches contain the scheduling rules used in evals 2 and 3.
