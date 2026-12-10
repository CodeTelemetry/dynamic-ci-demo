# CodeTelemetry Grader and Trunk Dynamic CI

Which fare tests should the Trunk Dynamic CI workflow run after a coding agent pushes? CodeTelemetry Grader checks what the agent ran on the commit. Trunk recommends which jobs to run, and GitHub Actions executes the workflow. The four evals use Trunk in learning mode. [Trunk Dynamic CI documentation](https://docs.trunk.io/dynamic-ci/getting-started) · [CodeTelemetry Grader documentation](https://codetelemetry.com/docs/integrations/grader)

Each eval shows two screenshots. The CodeTelemetry session log shows the recorded tool calls grouped into steps. Select it to open the public replay (free sign-in required). The Trunk screenshot opens the GitHub Actions run for the same commit.

| Eval | Recorded before push | Unit job in Trunk workflow | Integration job in Trunk workflow |
| --- | --- | --- | --- |
| [1 · Observe both systems](#eval-1--observe-both-systems) | Unit and integration | Ran | Ran |
| [2 · Reuse both suites](#eval-2--reuse-both-verified-suites) | Unit and integration | Skipped | Skipped |
| [3 · Fill the gap](#eval-3--run-only-the-missing-suite) | Unit only | Skipped | Ran |
| [4 · Sideload session impact](#eval-4--sideload-pre-push-evidence-into-trunk) | Unit and integration, 1 of 3 unit cases reached the edit | Ran | Ran |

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

## Eval 4 · Sideload pre-push evidence into Trunk

**Question.** Can Trunk weigh a measurement from the coding session itself? On `d3d61d9`, the agent changed the invalid-zone diagnostic. Its instrumented `make unit` run passed all three cases and observed that **one case executed the edited line**. Both integration tests also passed.

### How the pre-push count reached Trunk

1. **Local test runner.** During the recorded `make unit`, the instrumented runner counted distinct unit cases that executed edited lines in `fare.py`. It wrote `observed: 3`, `count: 1`, the head SHA and the merge-base SHA to `.git/fare-session-impact.json`. [Measurement code](https://github.com/CodeTelemetry/dynamic-ci-demo/blob/d3d61d928089f561f8e26b0ed3a14e2d48242576/scripts/measure-unit-impact.py#L47-L62)
2. **Git transport.** Before the branch push, the hook attached those fields as a Git note and pushed `refs/notes/trunk-impact/<head-sha>` to GitHub. The note travels separately from the branch. [Hook](https://github.com/CodeTelemetry/dynamic-ci-demo/blob/d3d61d928089f561f8e26b0ed3a14e2d48242576/.githooks/pre-push#L10-L24)
3. **Actions step output.** The workflow step named `session` fetched that note, checked the commit and base, and wrote this line to `$GITHUB_OUTPUT`. GitHub made its value available as `steps.session.outputs.impacts`. [Reader](https://github.com/CodeTelemetry/dynamic-ci-demo/blob/d3d61d928089f561f8e26b0ed3a14e2d48242576/scripts/read-session-impact#L7-L18)

   ```text
   impacts=[{"source":"fare-unit-tests-reaching-edited-lines","count":1}]
   ```

4. **Trunk API request.** The next step passed that output to the official Trunk action using the YAML below. The action parsed the array into its request body and posted it to `/v2/dynamic-ci/generate-plan` for `unit,integration`. [Demo workflow](https://github.com/CodeTelemetry/dynamic-ci-demo/blob/d3d61d928089f561f8e26b0ed3a14e2d48242576/.github/workflows/ci.yml#L29-L41) · [Trunk input parser](https://github.com/trunk-io/dynamic-ci/blob/b663a10c10bc4f10c2e09cffc8d6972ac0e5e79e/src/inputs.ts#L201-L210)

   ```yaml
   uses: trunk-io/dynamic-ci@b663a10c10bc4f10c2e09cffc8d6972ac0e5e79e
   with:
     token: ${{ secrets.TRUNK_API_TOKEN }}
     impacts: ${{ steps.session.outputs.impacts }}
     job-keys: unit,integration
   ```

**Verify receipt.** In the [Trunk job log](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48468170668/job/148886040903), step 3 prints the outgoing count. Step 4 shows the same action input, request ID `fbf6d0a9-451b-4557-8f01-34e99cfc9587`, and Trunk’s response for each job:

```text
[VOTE_NO_RUN] impact-reach: Change reaches 1 fare-unit-tests-reaching-edited-lines (within 3) for this job.
```

The hosted Grader scored the session **100/100**. Trunk received the measured count; the score and transcript stayed in CodeTelemetry. On the first run, Trunk received the input with Impact reach disabled. After enabling the signal and setting the source limit to three (the size of the unit suite), the second run recorded an **impact-reach vote to skip** on each job. The prior pass on the same SHA decided the overall recommendation. Learning mode ran both jobs, and both passed. [PR #11 and hook implementation](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/11) · [Grader verdict](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48468170667/job/148885393577) · [Trunk signal votes](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48468170668/job/148886040903) · [Impact reach documentation](https://github.com/trunk-io/dynamic-ci#impact-reach)

[CodeTelemetry · Session steps](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/8c7c8aab-ec21-4a76-b5b8-9d4665edf21f?service=claude-code&logView=steps)

[![Recorded unit run for the pre-push impact measurement.](docs/evals/04-sideload-session-steps.png)](https://codetelemetry.com/open/tm_a1865a26b3660565ee000033c54ab9b3/sessions/8c7c8aab-ec21-4a76-b5b8-9d4665edf21f?service=claude-code&logView=steps)

[Trunk Dynamic CI · GitHub Actions run](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48468170668/attempts/2)

[![Trunk planner, unit and integration jobs all passed on the second run.](docs/evals/04-sideload-trunk.png)](https://github.com/CodeTelemetry/dynamic-ci-demo/actions/runs/48468170668/attempts/2)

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

The default branch runs the baseline workflow. The linked PR branches contain the scheduling rules and pre-push hook used in evals 2 through 4.
