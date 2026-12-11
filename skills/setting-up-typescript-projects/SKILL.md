---
name: setting-up-typescript-projects
description: Adds TypeScript to a new Node project with a tsconfig that extends the @tsconfig/node base for the Node version in use, type checking with tsc, and tsx to run the source. Use when you create a new TypeScript project. Run it after setting-up-node-projects.
---

# Setting Up TypeScript Projects

This skill is for new projects. It adds a TypeScript layer on top of
`setting-up-node-projects`. Do that setup first. It sets pnpm, `.nvmrc`, oxlint,
Prettier and vitest.

## Defaults

| Concern        | Default                                                                        |
| -------------- | ------------------------------------------------------------------------------ |
| Base config    | `@tsconfig/node<major>`, where `<major>` is the Node major version in `.nvmrc` |
| Type checking  | `tsc` with `noEmit`, from TypeScript 7                                         |
| Lint           | `oxlint --type-aware`, which runs the type-aware rules with `oxlint-tsgolint`  |
| Running source | `tsx`. Node's own type stripping cannot run parameter properties               |
| Build          | None. `tsx` runs the source                                                    |

## Steps

1. **Run `setting-up-node-projects` first.** Read `<major>` from `.nvmrc`.
2. **Remove the JavaScript files** the Node setup copied: `src/index.js` and
   `test/smoke.test.js`.
3. **Copy this skill's `templates/` directory** into the project root. It adds
   `tsconfig.json`, `src/index.ts` and `test/smoke.test.ts`.
4. **Install the tools,** matched to the Node version:

   ```bash
   pnpm add -D --allow-build=esbuild typescript tsx oxlint-tsgolint \
     "@types/node@<major>" "@tsconfig/node<major>"
   ```

   `tsx` compiles with esbuild, whose install script pnpm blocks unless you allow it.
   pnpm records the approval in `pnpm-workspace.yaml`. Commit that file.

   Then edit `tsconfig.json` so that `extends` is `@tsconfig/node<major>/tsconfig.json`.
5. **Set the scripts:**

   ```bash
   pnpm pkg set scripts.start="tsx src/index.ts" scripts.typecheck="tsc" \
     scripts.lint="oxlint --type-aware" \
     scripts.check="prettier --check . && oxlint --type-aware && tsc"
   ```

6. **Run everything.** `pnpm run check`, `pnpm test` and `pnpm start` must all pass
   before you report done. Quote their output.

## What the tsconfig options do

| Option                               | Reason                                                                         |
| ------------------------------------ | ------------------------------------------------------------------------------ |
| `noEmit`                             | `tsc` only checks types. `tsx` runs the source, so there is no build           |
| `noUncheckedIndexedAccess`           | An index or key lookup can be `undefined`, as `writing-typescript` requires    |
| `noPropertyAccessFromIndexSignature` | A dynamic key needs bracket access, so it stands out                           |
| `allowImportingTsExtensions`         | Imports name the real `.ts` file                                               |
| `verbatimModuleSyntax`               | Type-only imports must use `import type`, so `tsx` can compile each file alone |

Do not set `erasableSyntaxOnly`. It rejects the constructor parameter properties that
`writing-typescript` uses for injected dependencies, such as
`constructor(private readonly db: Database)`. Node's own type stripping cannot run them,
so the project runs its source with `tsx`. The ast-grep rule `typescript-no-enums` still
reports `enum`, which `erasableSyntaxOnly` also rejects.

Do not set `strict`. TypeScript 6 and later enable it by default. `writing-typescript`'s
`references/compiler-config.md` requires `noUncheckedIndexedAccess` and
`noPropertyAccessFromIndexSignature` on top of `strict`. Use TypeScript 7. The editor's
`tsc --lsp` server needs it, and 5.9 cannot read `@tsconfig/node26`. TypeScript 7 has no
JavaScript API, so a tool that imports `typescript`, such as typescript-eslint, needs
the `@typescript/typescript6` alias that the TypeScript 7 release notes describe.

## Templates

| File                 | Purpose                                                  |
| -------------------- | -------------------------------------------------------- |
| `tsconfig.json`      | Extends the Node base and sets the five options above    |
| `src/index.ts`       | An entrypoint that exports `greet` and prints when run   |
| `test/smoke.test.ts` | The default tests, which start the entrypoint with `tsx` |

## Self-check

- [ ] `tsconfig.json` extends the `@tsconfig/node` package for the major version in
      `.nvmrc`.
- [ ] `pnpm run check` runs Prettier, oxlint and `tsc`, and a type error makes it fail.
- [ ] `tsx` runs the source in `start` and in the smoke test, and `tsconfig.json` does
      not set `erasableSyntaxOnly`.
- [ ] `pnpm run check`, `pnpm test` and `pnpm start` all pass, and I ran them after my
      last edit.
