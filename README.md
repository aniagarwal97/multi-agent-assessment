# Mali Home customer-service pilot

This project demonstrates a small part of a proposed four-week pilot for
10 human customer-service staff at a fictional retailer, Mali Home.
The example suggests a reply using an approved policy, or asks staff to handle
the question themselves. A person must check and send every reply.

The example uses a fixed list of supported questions and reply templates.
It does not call an AI model or connect to a ticket system. The PDF describes
how a live pilot could be built, measured and managed.

## Try the example

You need Python 3.10+ and Make. Open a terminal in the repository folder and run:

```sh
make setup
make demo
make test
```

- `make setup` prepares a local Python environment in `.venv`.
- `make demo` shows delivery, returns and unsupported-question examples.
- `make test` checks the expected results.

Setup installs this project and may download Python build tools. The application
and tests need no additional runtime packages. Use `make help` to see all commands.

To run one example:

```sh
make run
make run TICKET=examples/tickets/returns.json
make run TICKET=examples/tickets/unsupported.json
```

## What the results mean

Each input ticket needs an `id`, `question` and `language`, all nonempty strings.
Use fictional tickets only. Results are printed as JSON:

| Result | Meaning |
| --- | --- |
| `draft_for_review` | An approved policy matched. The output includes a suggested reply and the policy's ID, version and quoted text. A person must review it. |
| `manual_handling` | Staff need to handle the ticket. There is no suggested reply. The output explains why. |
| Error on stderr, exit code `2` | The input file could not be read, or its JSON or required fields were invalid. |

Both valid results exit with code `0`. Every valid result includes
`review_required=true`. The example has no review screen or ability to send replies.

A question must match one of the listed questions. Matching ignores case,
repeated spaces and trailing `.?!` punctuation; it does not understand new
wording. Missing, conflicting or unapproved policies lead to manual handling,
as do tickets declared to be in a language other than English. Policy approval
and the ticket's stated language are trusted example data, not independently checked.

`make test` runs two automated tests covering ten scenarios.
`make demo` displays examples; it does not check whether they are correct.

## Run with Docker instead

With Docker Desktop or Docker Engine running, you can skip local Python setup:

```sh
make docker-demo
make docker-test
```

Both commands build the image first. The first build needs access to Docker Hub.
The image contains the application, tests and fictional examples. It runs without
network access, as a non-root user, with a read-only filesystem and a temporary
folder for tests. Containers are removed when they finish.

## Find your way around

```text
.
├── pyproject.toml             # Python package and command settings
├── Makefile                  # Common commands
├── Dockerfile                # Container setup
├── src/pilot/                # Application code
├── tests/                    # Automated checks
├── examples/                 # Fictional policies and tickets
├── scripts/                  # Documentation checks
├── docs/RELEASE_CHECKLIST.md  # Template for a future launch and handover
└── dist/                     # Local PDF, if present; excluded from Git
```

See the [documentation index](docs/README.md) and
[release and handover checklist](docs/RELEASE_CHECKLIST.md).
The checklist is a template for future use; its boxes have not been completed.

## Submit and check the repository

Share the repository link and email the assignment PDF separately.
Run `make verify` to check the automated tests and documentation links.
Use `make checklist` to display the handover template.

Commit the code, settings, examples and documentation. `.gitignore` excludes
local environments, build output, `dist/`, Python caches, editor files and
local secrets. The repository does not need PDF-generation tools.

## Details for developers

Setup installs the package in editable mode, so local code edits are available
without reinstalling. To choose Python, use `make setup PYTHON=/path/to/python3`.
After setup, these commands also run individual examples:

```sh
.venv/bin/python -m pilot --ticket examples/tickets/delivery.json
.venv/bin/mali-pilot --ticket examples/tickets/returns.json
```

Run commands from the repository folder. Use `KB=path/to/kb.json` with `make run`
to select another fictional policy file. Set `RUN_PYTHON=...` only to an
interpreter with this package installed. To run directly from source:

```sh
PYTHONPATH=src python3 -m pilot --ticket examples/tickets/delivery.json
```

Docker uses a pinned multi-platform Python 3.14 slim image. Update its pinned
digest when changing the runtime. It uses `/app/src` to load the code and does
not install the application or download packages. The native and Docker test
commands run the same two tests. To run Docker without Make:

```sh
docker build -t jenosize-pilot:local .
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --tmpfs /tmp:rw,nosuid,nodev,noexec,size=16m jenosize-pilot:local
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --tmpfs /tmp:rw,nosuid,nodev,noexec,size=16m jenosize-pilot:local python -m unittest discover -s tests -p 'test_*.py' -v
```

To run another built-in ticket, append `python -m pilot --ticket
examples/tickets/returns.json` to the `docker run` command. Set
`DOCKER_IMAGE=your-name:tag` consistently with Make to change the image name.
`TICKET` and `KB` apply to local Python commands, not `make docker-demo`.
Containers use user/group ID 10001, with no host folders mounted or ports opened.

## Limits and who did what

All policies, retailer details and tickets are fictional. The program saves no
logs and makes no network calls. Terminal output can still be saved, so use
fictional IDs and content.

This example demonstrates the routing and output format. It does not show that
a live AI service is accurate, secure, privacy-compliant, cheaper or faster.
Those checks, integrations and operating procedures are proposed in the PDF.

The coding agent helped write the code, fictional examples, automated tests,
documentation and build tools. The candidate personally reviewed the codebase
and tests and confirmed that the implementation was working. Checks run by the
agent are separate from that personal review. The six-hour schedule is a work
budget; actual focused time was not independently tracked.
