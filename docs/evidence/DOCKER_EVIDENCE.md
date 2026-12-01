# Optional Docker execution: implementation and verification

Current-path note: the later [layout revision](LAYOUT_REVISION.md) supersedes this checkpoint's directory layout, package count and artifact hash where applicable.

Recorded: 2026-12-01 (Asia/Bangkok). User authorized the optional Docker addition.
This adds a second way to run the existing CLI/tests; application scope and the
eight-page PDF are unchanged. No image has been published or service deployed.

## Included support

- `Dockerfile`: Docker Official Python 3.14 slim, pinned to the multi-platform
  index digest below. No package installs or additional services.
- `.dockerignore`: allowlisted Python source/tests and fictional KB/tickets;
  explicitly excludes Python bytecode/cache directories as well.
- `make docker-build`, `make docker-demo`, `make docker-test`: optional host
  commands requiring a running Docker engine. Native commands remain available.
- Runtime options remove containers afterward, disable network access, use a
  read-only root filesystem, drop capabilities, disallow privilege escalation,
  and provide a 16 MiB temporary filesystem for test fixture files.
- Container user is UID/GID 10001. There are no ports, host mounts, API keys,
  PDF dependencies, Compose files or external application services.

Base index inspected directly using `docker buildx imagetools inspect
python:3.14-slim`:

```text
sha256:f57c4c23b985d95deea5bc5249e2f9c8a512b4cc9d5d3fd31900cbd2f5f0a604
```

Reference for explicit build context, minimal dependencies and digest pinning:
https://docs.docker.com/build/building/best-practices/

## Actual local results

Docker CLI/engine: 28.0.1. Tested platform: **linux/arm64** through the local
Docker Desktop engine. Container interpreter: **Python 3.14.10**. Other platforms
listed in the base manifest were not executed and are not claimed tested.

Ran `make docker-demo docker-test` successfully. Its shared build prerequisite
ran once, followed by three independent demo containers and the test container:

| Check | Observed outcome |
| --- | --- |
| Image build | Exit 0; no application dependencies downloaded/installed |
| Default delivery example | Sourced draft, KB-DELIVERY-001 v1, review required |
| Returns example | Sourced draft, KB-RETURNS-001 v1, review required |
| Unsupported order/refund example | Manual handling, null source and reply |
| Existing unittest suite | Exit 0; two checks / ten scenario subtests passed |
| Runtime inspection | UID 10001; exactly eight expected files under /app; no bytecode caches |

Initial image inspection revealed copied local bytecode caches. Tightened the
ignore rules, rebuilt, and reran all container examples/tests. The results above
refer to that corrected image. Runtime bytecode generation is also disabled.

Corrected local image ID:

```text
sha256:23a7528d68124f33a3f554917aa8bf4edce1cca833da13d34d11c381c74da96d
```

Image size reported by Docker: 144,945,345 bytes (uncompressed local image size,
not download size). `/app` contains only three `src/pilot/*.py` files, one test file,
one fictional knowledge-base JSON and three fictional ticket JSON files.

## Delivery and limits

The ZIP payload expands from 33 to **36 files plus manifest**: Dockerfile,
.dockerignore, and this evidence file are added. Image layers are not packaged;
the reviewer builds locally and needs registry access on the first build.
Updating the pinned base requires a deliberate digest refresh and rerun.

Container execution validates reproducibility of the same deterministic mock;
it does not add production integration, model quality evidence or real service
outcomes. Full PDF generation/packaging remains the native optional-authoring
workflow. All checks were assistant-run; candidate personal review is not claimed.
