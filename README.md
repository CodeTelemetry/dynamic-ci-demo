# Agent validation and Dynamic CI

A ticket machine calculates a fare from the number of zones traveled. A fare change gives us two independent questions. Did the coding agent run the unit and integration suites before pushing? Which suites did Trunk recommend running again on the pull request?

[Open the example pull request](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/1). Its first push changes the fare calculation. Its second push edits documentation. Open **Checks → Trunk Dynamic CI → Summary** on each run to see the reason for each decision, then compare it with the unit and integration job outcomes. A successful filter job means the action finished. Its summary distinguishes a service recommendation from a fallback.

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

**Trunk.** Enable the repository in Trunk, create a key with **Generate Dynamic CI plans**, and save it as the Actions secret `TRUNK_API_TOKEN`. The workflow calls the pinned official action on PRs. Each suite runs unless the action explicitly outputs `false`. Without a token, including on fork PRs, both run. [Trunk setup and behavior](https://github.com/trunk-io/dynamic-ci)

**CodeTelemetry.** Connect your coding client to the checkout and enable repository observation. Apply the two repository-scoped checks from [the Grader policy](.codetelemetry/grader.json) in your workspace and publish them. Configure the GitHub PR gate for this repository, commit the workspace-generated workflow to the default branch, and follow its GitHub Actions event-policy instructions. The policy file alone does not activate a hosted gate. [Connect client](https://github.com/CodeTelemetry/codetelemetry-mcp) · [PR gate setup](https://codetelemetry.com/docs/integrations/github-pr-gate)

## How the Grader informs Trunk

See it in action on [PR #2](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/2): open the Trunk job summary and compare the Grader verdict shown there with the job's per-suite recommendations.

On each PR push, Fare CI looks up the CodeTelemetry gate workflow for the same PR number and head SHA. A successful validation job lets Trunk use its `previous-result-on-pr` signal. Any other verdict sends that signal in the action’s `ignore-signals` input and runs both fare suites. A pass gives Trunk the scheduling decision for each suite.

The lookup waits about one minute for the gate. A missing result or an API error runs the suites immediately after the lookup ends. The Trunk job summary shows the head SHA, the observed verdict, and the signal policy before the per-job recommendations. Merge queue and main runs always execute both suites.
