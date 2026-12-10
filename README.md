# Run only the missing fare suite

[PR #3](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/3) pairs each CI job with its own CodeTelemetry Public Grader. Both published policies require successful execution on the exact commit after the final edit and before pushing.

| Recorded command | Hosted Grader | CI job covered |
| --- | --- | --- |
| `make unit` | `dynamic-ci-demo-unit` v2 | `unit` |
| `make integration` | `dynamic-ci-demo-integration` v2 | `integration` |

[PR #4](https://github.com/CodeTelemetry/dynamic-ci-demo/pull/4) is the trusted workflow setup for PR #3: it put the gate workflow on the default branch. The base-owned gate workflow evaluates each Grader. Fare CI reads the verified step for each suite on the PR number and head SHA and sends only uncovered job keys to Trunk Dynamic CI. A missing verdict runs that suite even if Trunk recommends skipping from historical data. Main and merge-queue builds run both suites.

To replay the unit-only scenario, commit the edit, record HEAD and a clean tree, run `make unit`, confirm HEAD and the clean tree again, and push in the same recorded session. The PR should show unit skipped and integration executed. Running only integration reverses the outcome.

The repository also requires the original combined pre-push Grader. Its result records whether the developer ran both suites locally. A unit-only session can complete the fare CI workflow while that separate merge requirement remains unsatisfied.
