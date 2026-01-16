# patchnote

semantic config diff tool. compares two config files (json/yaml/ini/toml) and emits human patch notes.

v1 goals:
- support common formats
- show **added / removed / changed** paths
- optional HTML diff report

## install

```bash
python -m pip install -e .
```

## usage

```bash
patchnote old.toml new.toml
patchnote old.json new.json --html diff.html
patchnote old.ini new.ini --format ini
```

## formats
- json: built-in
- toml: python 3.11+ (tomllib)
- ini: built-in (configparser)
- yaml: optional dependency (`pip install pyyaml`)
