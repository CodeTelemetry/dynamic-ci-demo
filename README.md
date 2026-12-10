# Agent validation and Dynamic CI

A ticket machine calculates a fare from the number of zones traveled. A fare change gives us two independent questions. Did the coding agent run the unit and integration suites before pushing? Which suites did Trunk recommend running again on the pull request?

[Open the example pull request](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/1). Its first push changes the fare calculation. Its second push edits documentation. Open **Checks → Trunk Dynamic CI → Summary** on each run to see the reason for each decision, then compare it with the unit and integration job outcomes. A successful filter job means the action finished. Its summary distinguishes a service recommendation from a fallback.

## Read the evidence for one revision

With GitHub CLI authenticated and jq installed, run:

```sh
scripts/compare 2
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
3. Open a PR, inspect the first run, then push a README clarification. Compare both Actions runs. Compare the Trunk recommendation with GitHub’s actual suite outcomes for each head.
4. For a GitHub merge queue, enable the queue in branch settings and require the unit and integration checks. The workflow subscribes to `merge_group` and runs both suites there. It also runs both on main and Trunk queue branch pushes.

## Connect the services

**Trunk.** Enable the repository in Trunk, create a key with **Generate Dynamic CI plans**, and save it as the Actions secret `TRUNK_API_TOKEN`. The workflow calls the pinned official action on PRs. Its job summary preserves Trunk’s recommendation alongside the decision to reuse verified pre-push results. [Trunk setup and behavior](https://github.com/trunk-io/dynamic-ci)

**CodeTelemetry.** Connect your coding client to the checkout and enable repository observation. Apply the two repository-scoped checks from [the Grader policy](.codetelemetry/grader.json) in your workspace and publish them. Configure the GitHub PR gate for this repository, commit the workspace-generated workflow to the default branch, and follow its GitHub Actions event-policy instructions. The policy file alone does not activate a hosted gate. [Connect client](https://github.com/CodeTelemetry/codetelemetry-mcp) · [PR gate setup](https://codetelemetry.com/docs/integrations/github-pr-gate)

## Reuse verified tests on a pull request

[PR #2](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/2) uses the published `dynamic-ci-demo` Grader v2 in CodeTelemetry Public. Its 100/100 pass rule requires successful `make unit` and `make integration` after the final edit and before push. The planner checks the base-controlled gate workflow for the same PR number and head SHA.

| Evidence at planning time | Unit and integration jobs on the PR |
| --- | --- |
| The exact-head gate passed | Skip both. The recorded session already ran both commands. |
| Failed, pending, missing, or unreadable verdict | Run both. The lookup waits up to about a minute for the gate. |

The Trunk step still requests a plan and reports what its scheduler recommends. GitHub Actions applies the Grader-based skip to these two jobs even when Trunk is learning. The mapping depends on both commands being mandatory in the hosted policy. Main and merge-queue builds run both suites against the integrated commit.
