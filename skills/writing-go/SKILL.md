---
name: writing-go
description: Go best practices. Use when you read, write or review a .go file.
---

# Writing Go

Apply `principle-boundary-discipline`, `principle-minimize-reader-load`,
`principle-model-the-domain` and `principle-twelve-factor` first. The personal `go-*`
ast-grep rules enforce the rest of the house style, and each finding says how to fix it.
This skill holds what those rules cannot check. Where a row names a linter, the repo's
`golangci-lint` can check it.

## Always

Relax one of these only with a reason you can state in one sentence.

| Rule                          | Summary                                                                                                                                                                                         |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Check every error             | Never discard a returned error with `_`. Lint: `errcheck`.                                                                                                                                      |
| Wrap with context             | `fmt.Errorf("load config: %w", err)`. Use `%w` inside the program, and `%v` where an error leaves it and callers must not depend on the cause.                                                  |
| Panic only for bugs           | Return an error for anything a caller can handle. A function that panics on bad input starts with `Must`, and runs only at startup.                                                             |
| No internals in client errors | Send a client a generic message. Log the detail on the server.                                                                                                                                  |
| Typed nil                     | A function that returns an interface returns a literal `nil`, never a nil pointer. A nil pointer in an interface is not `== nil`.                                                               |
| Nil map fields                | A map field is nil until you make it. Create it in the constructor, or lazily in the method that writes.                                                                                        |
| Slice aliasing                | `append` can write into a shared backing array. When you append to a slice you do not own, `slices.Clone` it first or use `s[:len(s):len(s)]`.                                                  |
| Defensive copies              | An exported method that returns an internal slice or map returns `slices.Clone` or `maps.Clone` of it.                                                                                          |
| Narrowing conversions         | Converting to a smaller integer type wraps silently. Check the range first. Lint: `gosec` `G115`.                                                                                               |
| Floats                        | No `==` on computed floats. No float for money.                                                                                                                                                 |
| Context lifetime              | Never pass a `nil` context, pass `context.TODO()`. Use `context.WithoutCancel` for work that must outlive the request. Call `cancel` on every path. Lint: `contextcheck`, `govet` `lostcancel`. |
| Context values                | Only request-scoped metadata, such as a request id. Never a function's inputs.                                                                                                                  |
| Goroutines exit               | Every goroutine has an owner, a way to stop, and a way to wait for it. Test packages that start goroutines with `goleak`.                                                                       |
| Channels                      | Only the sender closes. Signatures give the direction: `chan<-` or `<-chan`. Unbuffered unless a measurement justifies a buffer.                                                                |
| Groups of goroutines          | `errgroup.WithContext` when errors or cancellation matter, with `SetLimit` instead of a hand-written worker pool.                                                                               |
| Shared state                  | No concurrent map access without a lock. Hold no mutex across I/O. Run `go test -race ./...` in CI.                                                                                             |
| Timeouts and limits           | Every external call has a timeout. Bound every pool, queue and buffer. Lint: `noctx`.                                                                                                           |
| Close right after opening     | `defer x.Close()` on the line after the error check. Check the close error when you wrote to it. Lint: `bodyclose`, `sqlclosecheck`.                                                            |
| No mutable globals            | Build dependencies in constructors and pass them in. Lint: `gochecknoglobals`.                                                                                                                  |
| Settings, not environments    | Branch on a setting, not on the name of the environment.                                                                                                                                        |
| Early returns                 | Handle errors and edge cases first, and return.                                                                                                                                                 |
| Untrusted input               | `html/template` for HTML. `os.Root` for paths from users. Lint: `gosec`.                                                                                                                        |
| Secrets and tokens            | `crypto/rand` for tokens and keys. `subtle.ConstantTimeCompare` for secrets. No secret in the source. Run `govulncheck ./...`.                                                                  |
| Real tests                    | Test behavior through the public API. Use `testing/synctest` for code that waits on time.                                                                                                       |

## Preferences

Follow the repo when it already has a different convention. If you think the convention
is wrong, say so. Do not diverge silently.

| Rule                | Summary                                                                                                                                                                                                                |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Acronyms            | An acronym keeps one case: `URL`, `HTTPServer`, `xmlParser`.                                                                                                                                                           |
| No stutter          | The package name is part of every call: `http.Client`, not `http.HTTPClient`. A package with one main type names its constructor `New`.                                                                                |
| Boolean methods     | `Is`, `Has` or `Can` for a method that returns a boolean.                                                                                                                                                              |
| Short names         | A name's length matches its scope: `i` in a short loop, a full word at package level. Use one receiver name on every method of a type.                                                                                 |
| Sentinels and types | A sentinel for a condition the caller checks, with text that starts with the package: `errors.New("store: not found")`. A custom type when the caller needs data from the error. `errors.Join` for independent errors. |
| Package names       | Lowercase, one word, singular. An import alias only on a collision.                                                                                                                                                    |
| Declarations        | Field names in every composite literal. `var s []T` for an empty slice, unless JSON must show `[]`. Lint: `govet` `composites`.                                                                                        |
| Conditions          | Name the parts of a condition with three or more operands.                                                                                                                                                             |
| Parameters          | Group parameters in an options struct or use functional options. An option that can fail returns an error.                                                                                                             |
| Interfaces          | Accept interfaces and return structs. Define an interface where it is used, and keep it small. Check satisfaction at compile time: `var _ Store = (*SQLStore)(nil)`.                                                   |
| Values and pointers | Pass small types by value. Use a pointer to mutate, for a large struct, or when nil means something. Use one receiver kind for all methods of a type.                                                                  |
| Generics over `any` | A type parameter when the type set is known. `any` only when the value really can be anything.                                                                                                                         |
| Small API           | Unexport by default.                                                                                                                                                                                                   |
| Strings             | `strings.Builder` in a loop. `%q` for strings in error messages.                                                                                                                                                       |
| Table tests         | Table-driven with a `name` per case, passed to `t.Run`. `t.Parallel()` where tests are independent. One `_test.go` per source file.                                                                                    |
| Other tests         | `//go:build integration` for integration tests. Fuzz parsers. `Example` functions for exported API.                                                                                                                    |
| Doc comments        | Start with the name, and say what the signature cannot.                                                                                                                                                                |
| Performance         | Profile before you optimize, and compare with `benchstat`. Preallocate when you know the size. Set `GOMEMLIMIT` in a container.                                                                                        |

Examples: `references/patterns.md`.
