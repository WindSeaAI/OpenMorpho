# Contributing to OpenMorpho

## How to Submit a Morph Root

Each morph root is an `<S, A, R>` triplet stored in `morph-registry/core/`.

Steps:
1. Create `<name>.morph.json` in `morph-registry/core/`
2. Validate JSON against `morph-registry/schema/morph-root.schema.json`
3. Ensure all A (attributes) and R (relations) have clear semantic types
4. Submit a PR

## Code Style

- Python: [Black](https://github.com/psf/black)
- JSON: 2-space indentation

## PR Process

1. Fork this repo
2. Create feature branch: `git checkout -b feature/your-feature`
3. Commit: `git commit -m "Description"`
4. Push: `git push origin feature/your-feature`
5. Open a Pull Request

## Code of Conduct

See [community/CONSTITUTION.md](community/CONSTITUTION.md).
