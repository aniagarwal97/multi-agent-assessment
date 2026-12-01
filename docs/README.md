# Submission documentation

- [Release and handover checklist](RELEASE_CHECKLIST.md): reusable template with
  adoption instructions for another team. The checklist is unexecuted; it does
  not represent production approval.
- `submission/content.json`: editable content for the eight-page submission PDF,
  including discovery, management decisions, operating plans and client update.
- `submission/assets/fonts/`: embedded Inter fonts and their SIL Open Font License.

From the repository root, run `make setup-pdf`, `make pdf`, then
`make render-pdf` to inspect the generated pages. See the root
[README](../README.md) for setup, CLI/test, Docker and packaging commands.

The assignment's planning deliverables are presented in the PDF. Internal
project tracking, development notes and verification logs are not included in
this codebase or the submission ZIP.
