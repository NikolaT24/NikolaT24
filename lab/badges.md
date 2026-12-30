# Did this commit pass?

A green badge can still describe yesterday’s build while today’s change waits in the queue. The [badge checker](check_badges.py) compares the commit on `main` with the commit each workflow actually tested. Each result links to the relevant GitHub Actions run.

To check badges in another repository, use [Workflow Badge Check](https://github.com/NikolaT24/workflow-badge-check). The standalone Action supports different default branches and reports results in the job summary. The script below checks this profile’s links to push runs on `main`.

## Run the check

The [profile audit](https://github.com/NikolaT24/NikolaT24/actions/workflows/check-badges.yml) runs [Workflow Badge Check v1.0.0](https://github.com/NikolaT24/workflow-badge-check/releases/tag/v1.0.0) every Monday at 06:17 UTC and on demand. Open a run’s summary for the sampled commits and the matching push runs. A pending check can fail an audit while a build is still in progress. Run the audit again once the build finishes.

From the repository root, use Python 3.10 or later. No token, packages or account access are required. The first command checks one public project. The second checks every linked workflow in the [profile](../README.md).

```sh
python3 lab/check_badges.py NikolaT24/AccentMirror
python3 lab/check_badges.py
```

| Result | What the run establishes |
| --- | --- |
| `verified` | The latest matching push run passed on the sampled commit. |
| `unverified` | The check has yet to finish, or the recent history contains no matching run. |
| `failure`, `cancelled` or another conclusion | GitHub reported that outcome for the current run. |
| `unavailable` | The API could not supply a usable result. Other repositories are still checked. |

An earlier pass is linked separately when available. It cannot turn a pending or failed check green. The command exits with zero only if every selected workflow is verified.

## How it works

The README is the list of checks. Each linked badge names a public repository and a workflow file, filtered to pushes on `main`. The checker reads the [branch](https://docs.github.com/en/rest/branches/branches#get-a-branch) and the [30 most recent push runs](https://docs.github.com/en/rest/actions/workflow-runs#list-workflow-runs-for-a-repository) once per repository. Several workflows can share those two API calls. Large run histories can put a check outside that window. A push after the branch lookup needs a fresh check.

To add a workflow, copy a badge row in the README and change both the image URL and the workflow link. Run the offline tests before committing.

```sh
python3 lab/test_badges.py
```

For help, [open an issue](https://github.com/NikolaT24/NikolaT24/issues) with the workflow name and public run URL.
