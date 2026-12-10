---
name: writing-typescript
description: TypeScript best practices. Use when you read, write or review a .ts or .tsx file.
user-invocable: false
---

# Writing TypeScript

Apply `principle-keep-io-and-config-at-the-edges` and `principle-make-code-easy-to-follow` first. Where
a rule names a lint rule, turn it on in the repo's config. Check that the repo has the
plugin first.

## Always

Relax one of these only with a reason you can state in one sentence.

| Rule                            | Summary                                                                                                                                                                                                                                            |
| ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Strict compiler                 | Full `strict` plus the extra checks in `references/compiler-config.md`.                                                                                                                                                                            |
| `unknown` over `any`            | Data you do not know the shape of is `unknown`. Narrow it with a type guard. Lint: `@typescript-eslint/no-explicit-any`.                                                                                                                           |
| No assertion without validation | `as` only for a gap in TypeScript, such as a DOM element type. Never to silence an error, never twice. Lint: `@typescript-eslint/consistent-type-assertions`.                                                                                      |
| No `!`                          | Handle the absent case, or build the object so the value cannot be absent. Lint: `@typescript-eslint/no-non-null-assertion`.                                                                                                                       |
| Type guards                     | `typeof` and `instanceof` first, a discriminant check next, a custom `isX` guard last.                                                                                                                                                             |
| Strict equality                 | `===`, never `==`. Lint: `eqeqeq`.                                                                                                                                                                                                                 |
| `parseInt` radix                | `parseInt(x, 10)`, or `Number(x)`. Lint: `radix`.                                                                                                                                                                                                  |
| Numeric sort                    | Give `.sort()` a comparator for numbers. Lint: `@typescript-eslint/require-array-sort-compare`.                                                                                                                                                    |
| Array mutation                  | Know which methods change the array. Copy first, or use `toSorted()`.                                                                                                                                                                              |
| No dynamic `eval`               | No `eval()` or `new Function()` with dynamic input. Lint: `no-eval`, `no-new-func`, `@typescript-eslint/no-implied-eval`.                                                                                                                          |
| Untrusted keys                  | Never merge an untrusted object into a plain object. Check a key before bracket access. Lint: `security/detect-object-injection`.                                                                                                                  |
| Safe regex                      | No nested quantifiers or overlapping alternatives. Lint: `regexp/no-super-linear-backtracking`.                                                                                                                                                    |
| Large ids                       | Keep a large integer id as a string.                                                                                                                                                                                                               |
| `Promise.all`                   | It fails on the first rejection. Use `allSettled` when partial results are fine.                                                                                                                                                                   |
| Money                           | No `number` for money or financial math.                                                                                                                                                                                                           |
| No comments                     | Names and structure explain the code. Reasoning goes in the commit message. Silence no lint, format or type check. Lint: `@typescript-eslint/ban-ts-comment`.                                                                                      |
| Flat code                       | Return early instead of nesting a whole body in an `if`. Lint: `no-else-return`, `max-depth`.                                                                                                                                                      |
| Bind once                       | `const` by default. Reassign only to accumulate inside a loop. No ternary inside a ternary. Lint: `prefer-const`, `no-param-reassign`, `no-nested-ternary`.                                                                                        |
| No forwarding functions         | No function that only calls another with the same arguments.                                                                                                                                                                                       |
| Config at the edge              | Read `process.env` only in the config module. Branch on a setting, not on the environment name. Lint: `n/no-process-env`.                                                                                                                          |
| Domain names                    | No `utils`, `helpers`, `common` or `misc` module, and no scratch file. No `handle`, `dispatch`, `process` or `doX` function, and no `*Manager`, `*Wrapper` or `*Handler` class unless a framework needs the name. See `principle-name-things-by-what-they-do`. |
| Visible failures                | No empty `catch`, and no `catch` that swallows every error. No hand-written retry loop. Use a retry library or the client's retries. Lint: `no-empty`.                                                                                             |

## Preferences

Follow the repo when it already has a different convention. If you think the convention
is wrong, say so. Do not diverge silently.

| Rule                      | Summary                                                                                                                                                                                                          |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `type` over `interface`   | `interface` only for a contract that a class implements. Lint: `@typescript-eslint/consistent-type-definitions`.                                                                                                 |
| Naming                    | Type suffixes `Params`, `Config`, `Result`, `Props`, `State`, and `-er` for function types. Boolean prefixes `is`, `has`, `can`, `should`, `will`, never negative. Lint: `@typescript-eslint/naming-convention`. |
| Params objects            | A `FooParams` object for 3 or more arguments, any optional argument, or arguments whose meaning is unclear. Destructure it in the body.                                                                          |
| Named inline types        | Name an inline type with 3 or more properties, nesting, or a third use.                                                                                                                                          |
| Function declarations     | `function` for top-level functions. Arrows for callbacks, and `const` arrows only for a stable reference such as a React hook. Lint: `func-style`.                                                               |
| Async                     | Type the `Promise` return. `async`/`await`, not `.then()`. No `async` on a pure function. Lint: `@typescript-eslint/require-await`.                                                                              |
| Explicit signatures       | Type every signature. Let locals infer. Lint: `@typescript-eslint/explicit-module-boundary-types`, `@typescript-eslint/no-inferrable-types`.                                                                     |
| Readonly inputs           | Parameters are `Readonly<T>` or `readonly T[]`. Locals that accumulate are mutable. Lint: `@typescript-eslint/prefer-readonly-parameter-types`.                                                                  |
| `T[]` over `Array<T>`     | Lint: `@typescript-eslint/array-type`.                                                                                                                                                                           |
| `Record` for dynamic keys | Lint: `@typescript-eslint/consistent-indexed-object-style`. See `references/generics-and-utility-types.md`.                                                                                                      |
| Generics                  | Constrain them. Name them when there are several, such as `TItem`. Add none before a second use. Built-in utility types first, `type-fest` for deep ones.                                                        |
| Result unions             | Return a `FooResult` discriminated union for a failure the caller should handle. Throw only for bugs and broken invariants.                                                                                      |
| Error messages            | Lowercase fragments with context after a colon: `failed to connect: timeout after 5000ms`.                                                                                                                       |
| `null` for absent         | `undefined` means not set. Coalesce to `null` at the boundary with `?? null`. Optional parameters can use `?:`.                                                                                                  |
| Literal unions over enums | Lint: `no-restricted-syntax` on `TSEnumDeclaration`.                                                                                                                                                             |
| Named exports             | No default export. Lint: `import/no-default-export`.                                                                                                                                                             |
| No barrel files           | Import from the defining module. Lint: `barrel-files/avoid-barrel-files`.                                                                                                                                        |
| Import groups             | External, then internal aliases, then relative. Alphabetical within a group.                                                                                                                                     |
| Doc comments              | Only on exported API, and only for what the signature cannot say: units, ranges, side effects, error cases.                                                                                                      |
| Functions over classes    | A class for dependency injection, with `private readonly` fields. No `this` in object literals. Lint: `@typescript-eslint/prefer-readonly`, `no-invalid-this`. See `references/classes.md`.                      |
| Test data                 | Factory functions. See `references/test-data.md`.                                                                                                                                                                |

Examples: `references/patterns.md`. Runtime hazards: `references/sharp-edges.md`.
