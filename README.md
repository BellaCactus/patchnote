<div align="center">

# patchnote

config diff tool: compare two configs and output human-readable patch notes (optional html diff).

![python](https://img.shields.io/badge/python-3.11%2B-0b0b0b?style=for-the-badge)
![cli](https://img.shields.io/badge/interface-cli-ff78c8?style=for-the-badge)
![license](https://img.shields.io/badge/license-mit-0b0b0b?style=for-the-badge)

</div>

---

## what is this?

patchnote compares two configuration files and summarizes what changed in a way humans can scan.

it is meant for:
- updating tools without losing your settings
- explaining "what changed" between versions
- generating simple release notes from config diffs

---

## supported formats

- json
- toml
- ini

yaml can be supported if you install an extra parser (see below).

---

## install

requires python 3.11+.

```bash
python -m venv .venv
# windows
.venv\Scripts\activate
# mac/linux
source .venv/bin/activate

python -m pip install -U pip
python -m pip install -e .
```

optional yaml support:

```bash
python -m pip install pyyaml
```

---

## usage

compare two configs:

```bash
patchnote old.toml new.toml
patchnote old.json new.json
patchnote old.ini new.ini --format ini
```

write an html diff report:

```bash
patchnote old.json new.json --html diff.html
```

---

## output

- added keys
- removed keys
- changed values (with old -> new)

---

## license

MIT. see `LICENSE`.
