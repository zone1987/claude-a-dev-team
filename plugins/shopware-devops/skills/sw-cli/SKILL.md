---
name: sw-cli
description: shopware-cli: extension build, validate and zip, project commands, account and store upload, the full command reference, MCP server. Use when the request names shopware-cli.
---

# shopware-cli

The official CLI for building extensions and driving a project. Each command's flags are in the reference file.

**The installed binary is authoritative.** Check `shopware-cli --version` and `<command> --help` before relying on any
flag. [CLI-HELP.md](references/CLI-HELP.md) is the generated help of 0.22.0 and wins over the hand-written files where
they differ. Agents run it non-interactively: `-n --no-update-hint --no-ai-hint`.

## Reference map

- **[AGENT-WORKFLOWS.md](references/AGENT-WORKFLOWS.md)**: How an agent uses the CLI: command risk classes, project and extension validation, CI formats, `project create` questions, credentials, troubleshooting.
- **[CLI-HELP.md](references/CLI-HELP.md)**: Generated `--help` of every 0.22.0 command, including `ai`, `extension add`, `project dev`, `proxy`, `validate`, `sql`, `sbom`, `upgrade`.
- **[DOCKER.md](references/DOCKER.md)**: Docker-backed projects: host or container, console, database, Composer, environments.
- **[EXTENSION-ANONYMIZE.md](references/EXTENSION-ANONYMIZE.md)**: The `anonymize` section of an extension for `project dump --anonymize`.
- **[EXTENSION-STORE.md](references/EXTENSION-STORE.md)**: Store readiness of an extension, read-only check with findings classified by source.
- **[ACCOUNT.md](references/ACCOUNT.md)**: Commands for Shopware Account management and store publishing. [ACCOUNT-COMMANDS](references/ACCOUNT-COMMANDS.md).
- **[ALL-COMMANDS.md](references/ALL-COMMANDS.md)**: Source: `github.com/shopware/shopware-cli`. [ALL-COMMANDS-2](references/ALL-COMMANDS-2.md).
- **[COMMANDS-REFERENCE.md](references/COMMANDS-REFERENCE.md)**: All subcommands with flags.
- **[EXTENSION.md](references/EXTENSION.md)**: Commands for building, validating and packaging Shopware extensions. [EXTENSION-COMMANDS](references/EXTENSION-COMMANDS.md).
- **[INTERNAL-PACKAGES.md](references/INTERNAL-PACKAGES.md)**: Source: `github.com/shopware/shopware-cli/internal/`. [INTERNAL-PACKAGES-2](references/INTERNAL-PACKAGES-2.md).
- **[MCP-SERVER.md](references/MCP-SERVER.md)**: Shopware 6.7+ ships a native MCP server — connects AI clients directly to the shop.
- **[OVERVIEW.md](references/OVERVIEW.md)**: `shopware-cli` is a CLI written in Go for all Shopware DevOps tasks: extension build, project ma….
- **[PROJECT.md](references/PROJECT.md)**: Commands for managing the entire Shopware project. [PROJECT-COMMANDS](references/PROJECT-COMMANDS.md).
- **[REFERENCE.md](references/REFERENCE.md)**: Complete table of all `bin/console` commands by group plus Composer dev commands. [REFERENCE-COMPOSER-COMMANDS](references/REFERENCE-COMPOSER-COMMANDS.md), [REFERENCE-CONSOLE-COMMANDS](references/REFERENCE-CONSOLE-COMMANDS.md).

## Source

Distilled from [developer.shopware.com](https://developer.shopware.com) (hosting, deployment, PaaS, shopware-cli) and the shopware-cli reference, retrieved 2026-08-20.
CLI-HELP.md generated with `scripts/dump-cli-help.sh` from shopware-cli 0.22.0, 2026-11-30. AGENT-WORKFLOWS.md, DOCKER.md,
EXTENSION-ANONYMIZE.md and EXTENSION-STORE.md imported with `scripts/import-upstream-skills.sh` from
[shopware/shopware-cli `skills/`](https://github.com/shopware/shopware-cli/tree/01244943b306129886f990e787f2747fca777a72/skills)
at `01244943b306`, MIT licence, Copyright (c) 2022 shopware AG, 2026-11-30.
