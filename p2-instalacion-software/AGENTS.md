# Repository Guidelines

## Scope & Project Structure

This directory contains P2 (software installation) within the public ASR coursework repository. Follow the parent `../AGENTS.md` as well.

- `README.md`: exercise overview and demonstration requirements.
- `notas.md`: operational steps, execution evidence, and completion checklist.
- `practica2.pdf`: local practice handout.
- `../docs/extraidos/p2.txt` and `../docs/originales/1765823_practica2.pdf`: authoritative assignment references.
- `../docs/originales/`: supplied videos and package assets; `../scripts/`: shared download and transcription utilities.

Keep future P2 scripts here. Resolve discrepancies using the handout and example videos before summaries.

## Development & VM Commands

There is no repository build, test runner, or lint command. Perform package installation and compilation inside the designated Debian Trixie VirtualBox VM.

- `ssh -p 2222 usuario@localhost`: connect to `cliente1`; use port `3333` for the server.
- `sftp -P 3333 usuario@localhost`: transfer the DPKG command record to the server.
- `dpkg -S /usr/bin/yes`: identify the package owning a file.
- `apt-cache policy`: inspect configured repositories and package priorities.

Replace `usuario` with your own account. Take snapshots before and after changes. Follow the handout's recommendation to clone the powered-off client before installing the graphical environment.

## Style & Naming

Keep documentation concise and in Spanish, consistent with existing notes. Organize steps under exercise numbers `2.1`–`2.5`; use fenced shell blocks for command sequences. Distinguish host, client, and server commands explicitly. Match existing script style; no formatter or enforced indentation standard is configured here.

## Validation Guidelines

Validation is manual; no automated framework or coverage target applies. Compare actual outputs with the handout and videos, using `diff` where applicable. Record executed commands and results in `notas.md`; distinguish planned steps from completed work.

Verify SSH transfer, `vgs`, display-manager status, executable locations, `ldd`, and repository policy. Preserve downloaded and generated packages and compilation directories for the demonstration.

## Commits & Pull Requests

History uses concise Spanish summaries with practice prefixes, such as `P4: ...` or `P1-P8: ...`. Prefer focused commits named `P2: <change>`. For pull requests, describe affected exercises, VM validation, and remaining work; include screenshots when demonstrating graphical behavior.

## Security & Submission

Keep the repository private and use your own domain, account, and LVM identifiers. Never commit credentials, VM disks, snapshots, local transcriptions, or submission artifacts. Agents must never submit assignments, forum posts, or questionnaires to Campus; the student handles delivery.
