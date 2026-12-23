# Vergefold Python SDK

The Python client for the Vergefold API.

```sh
pip install vergefold
```

It needs Python 3.9 or later.

## Use your `vf login` sign-in

Sign in once with the command line (`vf login --workspace <slug>`). A script then
needs no credential of its own:

```python
from vergefold_login import client

vergefold = client()          # your default workspace, or client("acme")
for table in vergefold.tables.list().data:
    print(table.name)
```

The sign-in lasts 24 hours. After that, calls raise `LoginError` until you run
`vf login` again. A sign-in made with an older `vf` is not read either: run
`vf login` again.

## Use an app's client

For a job that runs without a person, install an app in your workspace and
use its client:

```python
from vergefold import Vergefold

vergefold = Vergefold(
    base_url="https://<slug>.vergefold.com/api/v1",
    client_id="...",
    client_secret="...",
)
```

`AsyncVergefold` is the same client for `asyncio`.

## Reference

A list answers one page: its rows are in `.data`.

The guide is at [vergefold.com/docs/platform/python-sdk](https://vergefold.com/docs/platform/python-sdk),
and every operation is in the API reference at [vergefold.com/docs](https://vergefold.com/docs).

This repository is published from Vergefold's own source. Changes made here
are overwritten by the next release.

Licensed under the Apache License, Version 2.0. See `LICENSE`.
