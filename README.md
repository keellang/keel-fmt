# keel-fmt

The official Keel source formatter. It parses with `keel_compiler`, prints canonical Keel, preserves comments, and reparses its output before returning it.

## Usage

```text
keel-fmt [OPTIONS] [PATHS...]
  --stdin       format stdin and write stdout
  --check       report files that would change
  --diff        print a diff without writing files
  --version     print keel-fmt 1.0.0
  --help        print usage
```

With no paths, the formatter recursively scans the current directory for `*.keel` files and skips `.git`, `target`, `.keel`, `_build`, and `node_modules`.

## Development

```text
keel test
keel build --release -o target/release/keel-fmt.exe
python scripts/test_fmt.py --fmt target/release/keel-fmt.exe --corpus D:\projects\keel-lang\std\src
```

## License

MIT + NO CLAUDE License (MITNC-1.0, `LicenseRef-MITNC-1.0`) — see [LICENSE](LICENSE).
