# PR Watch

[![Tests](https://github.com/hlNaveen/pr-watch/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/hlNaveen/pr-watch/actions/workflows/tests.yml)

Check public GitHub pull requests from the terminal. PR Watch uses the GitHub REST API, needs no token or external packages, and never writes to a repository.

## Quick start

Requires Python 3.9 or newer. From this repository:

```sh
python3 pr_watch.py 'docker/docs#26930' 'https://github.com/docker/docs/pull/26931'
```

The output links to each pull request and tells you whether it is open, a draft, merged, or closed without merging. If GitHub rejects or rate-limits a request, the tool reports the error.

## Tests

```sh
python3 -m unittest -v
```

The tests cover reference parsing and PR states. See the [GitHub REST API reference](https://docs.github.com/en/rest/pulls/pulls#get-a-pull-request).
