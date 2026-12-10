# TypeScript patterns

Examples for the rules in `SKILL.md`, in the same order.

## `unknown` over `any`

```typescript
// GOOD: unknown, then narrow with a type guard
function parseJSON(json: string): unknown {
  return JSON.parse(json);
}

// BAD
function parseJSON(json: string): any { ... }
```

## No assertion without validation

Acceptable: the DOM API cannot know the element type.

```typescript
const input = document.getElementById('email') as HTMLInputElement;
```

Bad: no runtime validation.

```typescript
const user = data as User;
const value = (someValue as any) as TargetType;
```

## No `!`

```typescript
// BAD: hides a real potential null
const value = map.get(key)!;

// GOOD: handle the absent case
const value = map.get(key);
if (value === undefined) throw new Error(`missing key: ${key}`);
```

Good: build the object with its connection, so the field is never unset.

```typescript
class Service {
  private constructor(private readonly connection: Connection) {}

  static async create(): Promise<Service> {
    return new Service(await createConnection());
  }
}
```

## Type guards

```typescript
// typeof and instanceof for primitives and classes
function processValue(value: unknown): string {
  if (typeof value === 'string') return value.toUpperCase();
  if (typeof value === 'number') return value.toString();
  throw new Error(`unsupported value type: ${typeof value}`);
}

// a discriminant check for a union
type Result = { type: 'ok'; data: string } | { type: 'error'; message: string };

function handleResult(result: Result): void {
  if (result.type === 'ok') {
    console.log(result.data);
  } else {
    console.error(result.message);
  }
}

// a custom guard, when nothing built in fits
function isUser(value: unknown): value is User {
  return (
    typeof value === 'object' &&
    value !== null &&
    'name' in value &&
    'email' in value
  );
}
```

## `type` over `interface`

```typescript
// GOOD: type for an object shape
type UserData = {
  readonly id: string;
  name: string;
  email: string | null;
};

// GOOD: interface for a class contract
interface UserStore {
  findById(id: string): Promise<User | null>;
}

class SqlUserStore implements UserStore {
  // implementation
}

// BAD: interface for an object shape
interface UserData {
  id: string;
  name: string;
}
```

Types compose with unions and intersections, support mapped types, and avoid declaration
merging.

## Naming

| Suffix       | Use                                                              | Example                             |
| ------------ | ---------------------------------------------------------------- | ----------------------------------- |
| `FooParams`  | Parameter objects: 3 or more arguments, any optional, or unclear | `CreateUserParams`                  |
| `FooConfig`  | Persistent configuration from storage                            | `DatabaseConfig`                    |
| `FooResult`  | Discriminated union return types                                 | `GetUserResult`                     |
| `-er`, `-or` | Function and callback types                                      | `UserUpdater`, `RequestTransformer` |
| `FooProps`   | React component props                                            | `ButtonProps`                       |
| `FooState`   | Component or application state                                   | `AppState`                          |

| Element                      | Convention                | Example                               |
| ---------------------------- | ------------------------- | ------------------------------------- |
| Variables and functions      | camelCase                 | `userName`, `getUser()`               |
| Types and classes            | PascalCase                | `UserData`, `UserService`             |
| Interfaces (class contracts) | PascalCase, no `I` prefix | `UserStore`                           |
| Constants                    | UPPER_CASE                | `MAX_RETRY_COUNT`, `API_ENDPOINT`     |
| Files                        | kebab-case                | `user-service.ts`, `process-order.ts` |

```typescript
// GOOD
const isActive = true;
const hasPermission = checkPermission();
const canEdit = user.role === 'admin';
const shouldRetry = attempts < MAX_RETRIES;

// Also fine: adjectives for state
type User = {
  active: boolean;
  visible: boolean;
};

// BAD: negative names
const isDisabled = false; // prefer isEnabled
const notReady = true;    // prefer isReady
```

## Params objects

```typescript
type CreateUserParams = {
  readonly name: string;
  readonly email: string;
  readonly age: number;
  readonly sendWelcome?: boolean;
};

// GOOD: destructure in the body, not in the parameters
function createUser(params: CreateUserParams): User {
  const { name, email, age, sendWelcome = true } = params;
  // implementation
}

// BAD: positional arguments for 3 or more
function createUser(name: string, email: string, age: number, sendWelcome?: boolean): User {
  // hard to call
}

// GOOD: 2 clear arguments need no params object
function divide(numerator: number, denominator: number): number {
  return numerator / denominator;
}

// GOOD: 2 unclear arguments do
function retry(params: RetryParams): Promise<void> {
  // clearer than retry(fetchData, 3)
}
```

## Named inline types

```typescript
// First and second use: inline is fine
const user1 = { id: '1', name: 'Alice', email: 'alice@example.com' };

// Third use: define the type
type User = { id: string; name: string; email: string };

// Before: 3 or more properties with nesting
function process(data: { user: { name: string; email: string }; theme: string }): void {}

// After
type UserInfo = { name: string; email: string };
type ProcessData = { user: UserInfo; theme: string };
function process(data: Readonly<ProcessData>): void {}
```

## Function declarations

```typescript
// GOOD: function declaration at the top level
function processUser(data: Readonly<UserData>): ProcessUserResult {
  // implementation
}

// GOOD: arrows for inline callbacks
const users = rawData.map(u => transformUser(u));
button.addEventListener('click', (e) => handleClick(e));

// GOOD: a const arrow for a stable reference
const handleSubmit = (event: FormEvent) => {
  event.preventDefault();
  // implementation
};
useEffect(() => { ... }, [handleSubmit]);

// BAD: a const arrow for a regular top-level function
const calculateTotal = (items: readonly Item[]): number => {
  return items.reduce((sum, item) => sum + item.price, 0);
};

// GOOD: a function declaration
function calculateTotal(items: readonly Item[]): number {
  return items.reduce((sum, item) => sum + item.price, 0);
}
```

Function declarations are hoisted and easy to find. Arrows capture the lexical `this`
and are short for callbacks.

## Async

```typescript
// GOOD: typed Promise return, async/await
async function fetchUser(id: string): Promise<User> {
  const response = await fetch(`/api/users/${id}`);
  return response.json();
}

// GOOD: Promise<void> for a side effect
async function saveUser(user: User): Promise<void> {
  await fetch('/api/users', { method: 'POST', body: JSON.stringify(user) });
}

// BAD: promise chains
function processUserData(id: string): Promise<ProcessedUser> {
  return fetchUser(id)
    .then(user => enrichUserData(user))
    .then(enriched => transformUser(enriched));
}

// BAD: async on a pure function
async function transformUser(user: User): Promise<TransformedUser> {
  return { fullName: `${user.firstName} ${user.lastName}` };
}

// GOOD: keep it synchronous
function transformUser(user: User): TransformedUser {
  return { fullName: `${user.firstName} ${user.lastName}` };
}
```

Use `async` for network requests, database calls, file I/O and concurrent work. Keep
pure calculations and data transformations synchronous.

## Explicit signatures

```typescript
// GOOD: explicit signature, inferred locals
function processUsers(users: readonly User[]): ProcessedUser[] {
  const results: ProcessedUser[] = [];
  for (const user of users) {
    const name = user.name;
    results.push({ id: user.id, name: name.toUpperCase() });
  }
  return results;
}

// BAD: missing return type
function processUsers(users: readonly User[]) { ... }

// BAD: annotations on locals
for (const user: User of users) {
  const name: string = user.name;
}
```

## Readonly inputs

```typescript
// GOOD: readonly parameters
function processData(
  data: Readonly<UserData>,
  config: Readonly<ProcessConfig>,
): ProcessResult {
  return { success: true };
}

// GOOD: readonly array parameter, mutable local result
function processItems(items: readonly Item[]): ProcessedItem[] {
  const results: ProcessedItem[] = [];
  for (const item of items) {
    results.push(transformItem(item));
  }
  return results;
}

// BAD: changes its argument
function processData(data: UserData): ProcessResult {
  data.processed = true;
}
```

```typescript
const numbers: number[] = [1, 2, 3];
function calculateAverage(numbers: readonly number[]): number {
  return numbers.reduce((a, b) => a + b, 0) / numbers.length;
}
```

For deeply nested structures, see `generics-and-utility-types.md`: Deep Immutability.

## Result unions

```typescript
// GOOD: a discriminated union for outcomes the caller handles
type GetUserResult =
  | { type: 'ok'; user: User }
  | { type: 'not_found' }
  | { type: 'forbidden' };

function getUser(id: string, requesterId: string): GetUserResult {
  const user = db.users.get(id);
  if (!user) return { type: 'not_found' };
  if (!canAccess(requesterId, user)) return { type: 'forbidden' };
  return { type: 'ok', user };
}

const result = getUser(id, requesterId);
switch (result.type) {
  case 'ok':
    return result.user;
  case 'not_found':
    // handle not found
  case 'forbidden':
    // handle forbidden
}

// BAD: throwing for an expected failure
function getUser(id: string): User {
  const user = db.users.get(id);
  if (!user) throw new Error('not found');
  return user;
}

// GOOD: throw for a failure that signals a bug or a broken input
function parseConfig(raw: string): Config {
  try {
    return JSON.parse(raw);
  } catch (e) {
    throw new Error('failed to parse config: invalid JSON');
  }
}
```

Ask whether the caller should handle the case. If yes, put it in the return type. If it
signals a bug or a state you cannot recover from, throw.

## Error messages

```typescript
// GOOD
throw new Error('failed to connect: timeout after 5000ms');
throw new Error(`user not found: id=${userId}`);

// BAD
throw new Error('Failed To Connect');
```

## `null` for absent

```typescript
type User = {
  name: string;
  phone: string | null;
};

function findUser(id: string): User | null {
  const user = database.users.get(id);
  return user ?? null;
}

type UserParams = {
  name: string;
  newsletter?: boolean;
};

// BAD: undefined for an absent value
function findUser(id: string): User | undefined { ... }
```

## Literal unions over enums

```typescript
// GOOD
type Status = 'pending' | 'active' | 'complete' | 'failed';

function processStatus(status: Status): void {
  switch (status) {
    case 'pending': ...
    case 'active': ...
    case 'complete': ...
    case 'failed': ...
  }
}

// BAD
enum Status {
  Pending = 'pending',
  Active = 'active',
}
```

Literal unions compose with discriminated unions and generate no runtime code.

## Named exports and no barrel files

```typescript
// GOOD
export function processUser(user: User): ProcessedUser { ... }
export type ProcessedUser = { id: string; name: string };

// BAD
export default function processUser(user: User): ProcessedUser { ... }

// GOOD: import from the defining module
import { UserService } from './user-service';
import type { User } from './types';

// BAD: import from a barrel, which hides where things live
import { UserService, type User } from './users';
```

## Import groups

```typescript
import { z } from 'zod';
import type { ReadonlyDeep } from 'type-fest';

import { DatabaseService } from '@/services/database';
import { Logger } from '@/services/logger';

import { UserRepository } from './user-repository';
import type { User, UserData } from './types';
```

## Doc comments

```typescript
// BAD: repeats the names and types
/**
 * Retrieves a user by ID.
 *
 * @param id - The user's unique identifier
 * @returns The user
 */
export function getUser(id: string): Promise<User | null>;

// GOOD: says what the signature cannot
/** Returns null when the user was deleted. Reads from the replica, so it can lag by seconds. */
export function getUser(id: string): Promise<User | null>;

export type CreateUserParams = {
  readonly name: string;
  readonly email: string;
  /** Defaults to true. Set to false when an admin imports users in bulk. */
  readonly sendWelcome?: boolean;
};
```

A doc comment is not a code comment, and it holds no history. If a comment would warn
against a mistake, make the mistake impossible with a type, an API or a lint rule.
