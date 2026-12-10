# CodeTelemetry Grader and Trunk Dynamic CI

Which fare tests should the Trunk Dynamic CI workflow run after a coding agent pushes? CodeTelemetry Grader checks what the agent ran on the commit. Trunk recommends which jobs to run, and GitHub Actions executes the workflow. The four evals use Trunk in learning mode. [Trunk Dynamic CI documentation](https://docs.trunk.io/dynamic-ci/getting-started) · [CodeTelemetry Grader documentation](https://codetelemetry.com/docs/integrations/grader)

Each eval shows two screenshots. The CodeTelemetry session log shows the recorded tool calls grouped into steps. Select it to open the public replay (free sign-in required). The Trunk screenshot opens the GitHub Actions run for the same commit.

| Eval | Recorded before push | Unit job in Trunk workflow | Integration job in Trunk workflow |
| --- | --- | --- | --- |
| [1 · Observe both systems](#eval-1--observe-both-systems) | Unit and integration | Ran | Ran |
| [2 · Reuse both suites](#eval-2--reuse-both-verified-suites) | Unit and integration | Skipped | Skipped |
| [3 · Fill the gap](#eval-3--run-only-the-missing-suite) | Unit only | Skipped | Ran |
| [4 · Measure changed fare scenarios](#eval-4--measure-changes-in-ticket-machine-behavior) | Unit, integration and five base/head fare comparisons | Ran | Ran |

## Eval 1 · Observe both systems

**Question.** What happens when CodeTelemetry and Trunk report independently? On `97ca8e8`, the recorded session passed four unit tests and two integration tests. The combined Grader scored 100/100. Trunk recommended skipping both jobs based on the previous successful PR run and the small diff. In learning mode, both jobs ran and passed. [PR #1](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/1#issuecomment-7570316914) · [Grader verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48438311874/job/148782924338)

[CodeTelemetry · Session steps](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/370b3068-9182-4f03-8618-d720d330acea?service=claude-code&logView=steps)

[![Recorded commands for eval 1. Four unit tests and two integration tests passed before the clean commit was pushed.](docs/evals/01-observe-both-session-steps.png)](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/370b3068-9182-4f03-8618-d720d330acea?service=claude-code&logView=steps)

[Trunk Dynamic CI · GitHub Actions run](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48438317666/attempts/1)

[![Both unit and integration ran in the Trunk workflow on GitHub Actions.](docs/evals/01-advisory.png)](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48438317666/attempts/1)

## Eval 2 · Reuse both verified suites

**Question.** Can the Trunk workflow skip both jobs when the Grader verifies both suites on the exact commit? On `704487d`, the session passed three unit tests and two integration tests before pushing. The Grader scored 100/100. The Trunk workflow used that verdict to skip both jobs on the first run. Trunk independently recommended skipping both. **Five tests ran locally, zero repeated in the Trunk workflow.** [PR #2](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/2#issuecomment-7570696234) · [Grader verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48441090504/job/148792662845)

[CodeTelemetry · Session steps](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/3f0179ff-3cf7-4488-85fa-e9f65443a57a?service=claude-code&logView=steps)

[![Recorded commands for eval 2. Three unit tests and two integration tests passed between matching clean HEAD checks.](docs/evals/02-reuse-both-session-steps.png)](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/3f0179ff-3cf7-4488-85fa-e9f65443a57a?service=claude-code&logView=steps)

[Trunk Dynamic CI · GitHub Actions run](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48441093707/attempts/1)

[![Both verified suites skipped in the Trunk workflow on GitHub Actions.](docs/evals/02-reuse-both.png)](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48441093707/attempts/1)

## Eval 3 · Run only the missing suite

**Question.** Can the Trunk workflow fill one gap in the agent’s validation? On `e4c36d9`, the session ran only the three unit tests. The unit Grader scored 100/100 and the integration Grader scored 0/100. The planner sent only `integration` to Trunk. Trunk favored a historical skip, but the workflow required the uncovered suite to run. **Three tests ran locally and two in the Trunk workflow.** [Unit verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48442786036/job/148798698614) · [Integration verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48442786036/job/148798699262) · [Trunk request](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48442792982/job/148798589022)

[CodeTelemetry · Session steps](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/fc4edd28-6f98-44ed-b03c-bf3be55e2859?service=claude-code&logView=steps)

[![Recorded commands for eval 3. Only the three unit tests ran between the clean HEAD checks and the push.](docs/evals/03-run-missing-session-steps.png)](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/fc4edd28-6f98-44ed-b03c-bf3be55e2859?service=claude-code&logView=steps)

[Trunk Dynamic CI · GitHub Actions run](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48442792982/attempts/1)

[![Unit skipped and integration ran in the Trunk workflow on GitHub Actions.](docs/evals/03-run-missing.png)](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48442792982/attempts/1)

The Trunk workflow passed. The repository’s original combined merge check still required both suites before push, so it scored 50/100 and blocked the merge. [PR #3 results](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/3#issuecomment-7570935532)

## Eval 4 · Measure changes in ticket-machine behavior

**Which passenger trips actually changed?** On `5ddfdeb`, a recorded session executed five ticket-machine scenarios against the merge base and the PR head. Zero-zone and negative-zone trips displayed a new rejection message that includes the supplied zone count. The three valid trips still cost 200, 275 and 500 cents. **Two of five scenarios changed.** The session also passed four unit tests and two integration tests. The hosted Grader scored the commit 100/100. [Measurement code](https://github.com/CodeTelemetry/dynamic-ci-demo/blob/5ddfdeba82b48f52fdad701418911e047c2c3894/scripts/measure-fare-impact) · [Public replay](https://codetelemetry.com/public/sessions/pub_afJWZ-FgOyuLrATWpZUzUJLZ1cllYG5qL_QkU_8ByE4) · [Grader verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48487127619/job/148949500004)

The Trunk job reads the published CodeTelemetry replay over HTTP. The repository variable `CODETELEMETRY_REPLAY_PR_11` selects the recording. The reader requires the recorded base and head to match this PR, verifies the five pairs of outcomes, and counts the differences. It passes this JSON to the official action’s `impacts` input. [Replay reader](https://github.com/CodeTelemetry/dynamic-ci-demo/blob/5ddfdeba82b48f52fdad701418911e047c2c3894/scripts/read-session-impact) · [Trunk workflow](https://github.com/CodeTelemetry/dynamic-ci-demo/blob/5ddfdeba82b48f52fdad701418911e047c2c3894/.github/workflows/ci.yml) · [Trunk impact reach](https://github.com/trunk-io/dynamic-ci#impact-reach)

```json
[{"source":"codetelemetry-changed-fare-scenarios","count":2}]
```

On the same commit, the first run had no replay selected and sent `[]`. The rerun fetched the measured outcomes from CodeTelemetry. The second attempt sent the count before a source limit had been configured and Trunk listed no impact vote. For the third attempt, we set the largest narrow change to one scenario. Trunk returned **`[VOTE_RUN] impact-reach` for both jobs** because two scenarios exceeded that limit. Its final recommendation was still **skip both** because both jobs had already passed on this exact commit. Learning mode ran both suites and they passed. [Run before configuring the limit](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48487132282/job/148957418431) [Control run](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48487132282/attempts/1) · [Trunk’s response](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48487132282/job/148958228206)

**Removing the replay-selection step.** A production integration could add an impact field to the existing CodeTelemetry PR gate response. GitHub already sends the repository and exact head to that endpoint with an OIDC token. The backend would resolve the graded session and return the merge base, head, source, count and evidence link. The trusted planner would pass the matching impact to Trunk and require both suites when evidence is unavailable. This demo uses the public replay endpoint and a repository variable. [CodeTelemetry PR gate](https://codetelemetry.com/docs/integrations/github-pr-gate)

[![CodeTelemetry session steps with the recorded five-trip comparison expanded.](docs/evals/04-runtime-session-steps.png)](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/3350b57f-c8f3-42f5-ba60-e842cae1ec2a?service=claude-code&logView=steps)

[![Trunk Dynamic CI and the two fare jobs on the run with the published replay.](docs/evals/04-runtime-trunk.png)](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48487132282/attempts/3)

The Session steps view follows the [Grader lab’s session comparison format](https://github.com/CodeTelemetry/grader-issue-lab#what-the-gate-sees). See also the [HotROD validation comparisons](https://github.com/CodeTelemetry/hotrod#grader-demo).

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

The default branch runs the baseline workflow. The linked PR branches contain the scheduling rules and runtime impact measurement used in evals 2 through 4.
