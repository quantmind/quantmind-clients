# Rust client

`quantmind` is an asynchronous Rust crate for the
[Quantmind API](https://api.quantmind.com/v1/docs). Its methods and models are
generated from the OpenAPI spec of the API. It needs Rust 1.88 or later.

The crate is not on crates.io yet, so add it from the git repository:

```bash
cargo add quantmind --git https://github.com/quantmind/quantmind-clients
```

## Create a client

A client reads its settings from the environment:

| Setting | Variable |
|---|---|
| API token | `QUANTMIND_API_TOKEN` |
| organization id | `QUANTMIND_ORG_ID` |

```rust
use quantmind::Quantmind;

let cli = Quantmind::from_env()?;
```

The settings can also be given in the code:

```rust
let cli = Quantmind::builder().token("your-token").org_id("your-org-id").build()?;
```

`cli.with_org("another-org-id")` returns a client for another organization, which
shares the connections of the first one.

In a GitHub Actions job with the `id-token: write` permission no token is needed: a
client created with `from_env` signs in as the app which has the job as an identity.

## Call the API

Each operation of the API is a method, named after the id of the operation. The
parameters of the path are arguments, and the query is a struct of its own:

```rust
use quantmind::models::GetSecuritiesQuery;

let org = cli.get_org("quantmind").await?;
let query = GetSecuritiesQuery::new().search("btc").limit(100);
let page = cli.get_securities(&query).await?;
```

A method that sends data takes a model. Its `new` function has the required fields,
and one method sets each of the others:

```rust
use quantmind::models::CreateWatchlist;

let watchlist = CreateWatchlist::new("crypto").description("The ones to follow");
let watchlist = cli.create_watchlist(&watchlist).await?;
```

## Read a list in pages

A list with pages returns a `Page`, with its `items` and the `cursor` of the next
page:

```rust
let mut query = GetSecuritiesQuery::new();
loop {
    let page = cli.get_securities(&query).await?;
    query.cursor = page.cursor.clone();
    for security in page {
        println!("{}", security.symbol);
    }
    if query.cursor.is_none() {
        break;
    }
}
```

## Handle an error

`Error::Api` is an error the API answered with. It has the status, the message and
the whole body of the response:

```rust
match cli.get_org("unknown").await {
    Ok(org) => println!("{}", org.id),
    Err(error) if error.is_not_found() => println!("no such organization"),
    Err(error) => return Err(error),
}
```
