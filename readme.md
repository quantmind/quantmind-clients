# Quantmind Clients

[![PyPI version](https://badge.fury.io/py/metablock.svg)](https://badge.fury.io/py/metablock)
[![qm release](https://img.shields.io/github/v/release/quantmind/quantmind-clients?label=qm)](https://github.com/quantmind/quantmind-clients/releases/latest)
[![docs](https://github.com/quantmind/quantmind-clients/actions/workflows/docs-metablock.yml/badge.svg)](https://github.com/quantmind/quantmind-clients/actions/workflows/docs-metablock.yml)

The clients of the [Metablock API](https://api.metablock.io/v1/docs) and of the
[Quantmind API](https://api.quantmind.com/v1/docs). The repository has four
components:

- [Metablock for Python](#metablock-for-python): the `metablock` package, with the `metablock` command line
- [Metablock for Rust](#metablock-for-rust): the `metablock` crate
- [Quantmind for Rust](#quantmind-for-rust): the `quantmind` crate
- [qm](#qm): the command line for the Quantmind API

## Metablock for Python

`metablock` is an asynchronous Python client for the Metablock API. It has one
manager for each group of endpoints, such as `cli.spaces` or `cli.servers`, and
returns typed Pydantic models. It needs Python 3.12 or later.

```bash
pip install metablock
```

Set the API token in the `METABLOCK_API_TOKEN` environment variable and the id of
the organization in `METABLOCK_ORG_ID`:

```python
from metablock import Metablock

async with Metablock() as cli:
    spaces = await cli.spaces.get_list()
```

The `cli` extra adds the `metablock` command line, which applies block manifests,
ships HTML blocks and deploys applications:

```bash
pip install "metablock[cli]"
metablock --help
```

- [Documentation](https://py.metablock.io/)
- [Source and readme](./python/readme.md)
- [Release notes](./docs/release-notes.md)

## Metablock for Rust

`metablock` is an asynchronous Rust client for the Metablock API, with one method
for each operation. It needs Rust 1.88 or later. The crate is not on crates.io yet,
so add it from this repository:

```bash
cargo add metablock --git https://github.com/quantmind/quantmind-clients
```

`from_env` reads the same environment variables as the Python client:

```rust
use metablock::Metablock;

let cli = Metablock::from_env()?;
for space in cli.get_spaces().await? {
    println!("{} {}", space.name, space.domain);
}
```

- [Documentation](https://py.metablock.io/rust/)
- [Source](./rust/crates/metablock)

## Quantmind for Rust

`quantmind` is an asynchronous Rust client for the Quantmind API, with one method
for each operation. It builds on the `metablock` crate, needs Rust 1.88 or later and
is not on crates.io yet:

```bash
cargo add quantmind --git https://github.com/quantmind/quantmind-clients
```

`from_env` reads the API token from `QUANTMIND_API_TOKEN` and the id of the
organization from `QUANTMIND_ORG_ID`:

```rust
use quantmind::Quantmind;
use quantmind::models::GetSecuritiesQuery;

let cli = Quantmind::from_env()?;
let query = GetSecuritiesQuery::new().search("btc").limit(100);
for security in cli.get_securities(&query).await? {
    println!("{} {}", security.exchange, security.symbol);
}
```

- [Documentation](https://clients.quantmind.com/rust/)
- [Source](./rust/crates/quantmind)
- [Release notes](./docs-quantmind/qm-release-notes.md)

## qm

`qm` is the command line for the Quantmind API. It has one command for each
operation and prints the response as JSON. It is a single program for Linux, macOS
and Windows, and needs nothing else installed.

On Linux and macOS:

```bash
curl -fsSL https://github.com/quantmind/quantmind-clients/releases/latest/download/install.sh | sh
```

On Windows, in PowerShell:

```powershell
irm https://github.com/quantmind/quantmind-clients/releases/latest/download/install.ps1 | iex
```

Log in from the browser, then run a command:

```bash
qm login
qm securities get-securities --search btc --limit 10
```

`qm update` updates it to the latest release.

- [Documentation](https://clients.quantmind.com/qm/), with the other ways to install it and to sign in
- [Commands](https://clients.quantmind.com/qm-reference/)
- [Source](./rust/crates/quantmind-cli)
- [Release notes](./docs-quantmind/qm-release-notes.md)

## Development

The repository has these folders:

- `python/`: the `metablock` Python package and its tests
- `rust/`: the three Rust crates, `metablock`, `quantmind` and `quantmind-cli`
- `codegen/`: the generator of the Rust clients and of the `qm` commands
- `specs/`: the OpenAPI specs of the two APIs
- `docs/`: the Metablock documentation, <https://py.metablock.io/>
- `docs-quantmind/`: the Quantmind documentation, <https://clients.quantmind.com/>

For the Python client, install
[uv](https://docs.astral.sh/uv/getting-started/installation/), then:

```bash
make py-install
make py-lint
make py-test
```

The Python tests call the live API, and are skipped without a `METABLOCK_API_TOKEN`.

For the Rust crates, install [Rust](https://rustup.rs), then:

```bash
make rs-lint
make rs-test
```

`make docs` builds the Metablock documentation, `make docs-quantmind` the Quantmind
one, and `make help` lists all the targets.

The Python models, the Rust clients and the `qm` commands are generated from the
specs: never edit them by hand. The `schema` workflow downloads the specs every day
and, when one changed, opens a pull request that updates the clients.
