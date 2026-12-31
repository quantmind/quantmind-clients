# Quantmind Clients

[Quantmind](https://quantmind.com) is a platform for algorithmic trading. Its data
and its services are available through the
[Quantmind API](https://api.quantmind.com/v1/docs), a REST API described by an OpenAPI
specification.

This site documents the two clients of that API:

- [`qm`](qm.md), the command line, for Linux, macOS and Windows
- [`quantmind`](rust.md), the Rust crate

Both are generated from the specification, with one command or one method for each
operation.

## Command line

On Linux and macOS:

```bash
curl -fsSL https://github.com/quantmind/quantmind-clients/releases/latest/download/install.sh | sh
```

On Windows, in PowerShell:

```powershell
irm https://github.com/quantmind/quantmind-clients/releases/latest/download/install.ps1 | iex
```

Then log in and run a command:

```bash
qm login
qm securities get-securities --search btc --limit 10
```

The [guide](qm.md) has the other ways to install it, and the
[commands](qm-reference.md) page lists every command.

## Rust

```bash
cargo add quantmind --git https://github.com/quantmind/quantmind-clients
```

The [guide](rust.md) shows how to create a client and call the API.
