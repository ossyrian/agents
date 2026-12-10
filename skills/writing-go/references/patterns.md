# Go patterns

Examples for the rules in `SKILL.md`, in the same order. Adapted in part from
`samber/cc-skills-golang` (MIT).

## Wrap with context

```go
var ErrNotFound = errors.New("store: not found")

type ValidationError struct {
	Field string
}

func (e *ValidationError) Error() string {
	return fmt.Sprintf("invalid field %q", e.Field)
}

func LoadUser(ctx context.Context, s Store, id string) (*User, error) {
	u, err := s.Get(ctx, id)
	if err != nil {
		return nil, fmt.Errorf("load user %q: %w", id, err)
	}
	return u, nil
}

func describe(err error) string {
	if errors.Is(err, ErrNotFound) {
		return "missing"
	}
	if ve, ok := errors.AsType[*ValidationError](err); ok {
		return "bad " + ve.Field
	}
	return "unknown"
}
```

Before Go 1.26, use `var ve *ValidationError; errors.As(err, &ve)`.

## Typed nil

```go
// Bad: returns a non-nil interface that holds a nil pointer
func handlerBad(enabled bool) http.Handler {
	var h *apiHandler
	if !enabled {
		return h
	}
	return &apiHandler{}
}

// Good
func handler(enabled bool) http.Handler {
	if !enabled {
		return nil
	}
	return &apiHandler{}
}
```

## Nil map fields, defensive copies

```go
type Registry struct {
	items map[string]int
	hosts []string
}

func (r *Registry) Add(name string, val int) {
	if r.items == nil {
		r.items = make(map[string]int)
	}
	r.items[name] = val
}

func (r *Registry) Hosts() []string {
	return slices.Clone(r.hosts)
}
```

## Slice aliasing

```go
func withSuffix(base []int, n int) []int {
	// Bad: append(base, n) may write into the caller's backing array
	return append(base[:len(base):len(base)], n)
}
```

## Narrowing conversions

```go
func toInt32(v int64) (int32, error) {
	if v > math.MaxInt32 || v < math.MinInt32 {
		return 0, fmt.Errorf("value %d overflows int32", v)
	}
	return int32(v), nil
}
```

## Context lifetime

```go
func (s *OrderService) Create(ctx context.Context, o Order) error {
	ctx, cancel := context.WithTimeout(ctx, 5*time.Second)
	defer cancel()
	_, err := s.db.ExecContext(ctx, "INSERT INTO orders (id) VALUES ($1)", o.ID)
	return err
}
```

## Goroutines exit, groups of goroutines

```go
func fetchAll(ctx context.Context, c *Client, ids []string) ([]Item, error) {
	items := make([]Item, len(ids))
	g, ctx := errgroup.WithContext(ctx)
	g.SetLimit(8)
	for i, id := range ids {
		g.Go(func() error {
			item, err := c.Fetch(ctx, id)
			if err != nil {
				return fmt.Errorf("fetch %q: %w", id, err)
			}
			items[i] = item
			return nil
		})
	}
	if err := g.Wait(); err != nil {
		return nil, err
	}
	return items, nil
}

func produce(ctx context.Context, out chan<- Event, events []Event) {
	defer close(out)
	for _, e := range events {
		select {
		case out <- e:
		case <-ctx.Done():
			return
		}
	}
}
```

## Timeouts and limits

```go
func newHTTPClient() *http.Client {
	return &http.Client{
		Timeout: 10 * time.Second,
		Transport: &http.Transport{
			MaxIdleConnsPerHost: 32,
		},
	}
}
```

## No mutable globals

```go
func NewUserRepository(db *sql.DB) *UserRepository {
	return &UserRepository{db: db}
}
```

## Early returns and named conditions

```go
func parseInput(data []byte) (*Result, error) {
	if len(data) == 0 {
		return nil, errors.New("empty data")
	}
	parsed, err := parse(data)
	if err != nil {
		return nil, fmt.Errorf("parse: %w", err)
	}
	return transform(parsed), nil
}

func canEdit(u User, r Resource) bool {
	isAdmin := u.Role == RoleAdmin
	isOwner := r.OwnerID == u.ID
	isPublicVerified := r.IsPublic && u.IsVerified
	return isAdmin || isOwner || isPublicVerified
}
```

## Untrusted input and secrets

```go
func readUpload(dir, name string) ([]byte, error) {
	root, err := os.OpenRoot(dir)
	if err != nil {
		return nil, err
	}
	defer root.Close()
	return root.ReadFile(name)
}

func newToken() string {
	return rand.Text()
}

func validKey(got, want []byte) bool {
	return subtle.ConstantTimeCompare(got, want) == 1
}
```

## Real tests

```go
func TestCalculatePrice(t *testing.T) {
	tests := []struct {
		name      string
		quantity  int
		unitPrice float64
		expected  float64
	}{
		{name: "single item", quantity: 1, unitPrice: 10, expected: 10},
		{name: "bulk discount", quantity: 100, unitPrice: 10, expected: 900},
		{name: "zero quantity", quantity: 0, unitPrice: 10, expected: 0},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			t.Parallel()
			got := CalculatePrice(tt.quantity, tt.unitPrice)
			if got != tt.expected {
				t.Errorf("CalculatePrice(%d, %v) = %v, want %v", tt.quantity, tt.unitPrice, got, tt.expected)
			}
		})
	}
}

func TestSessionExpires(t *testing.T) {
	synctest.Test(t, func(t *testing.T) {
		s := NewSession(time.Minute)
		time.Sleep(time.Minute)
		synctest.Wait()
		if !s.Expired() {
			t.Fatal("session did not expire")
		}
	})
}

func TestMain(m *testing.M) {
	goleak.VerifyTestMain(m)
}
```

With testify, build the assertion inside the subtest. `assert.New(t)` in the parent
reports a subtest's failure against the parent.

## No stutter

```go
// In package dbpool:
type Pool struct{}      // not DBPool
type Option func(*Pool) // not PoolOption

func New(opts ...Option) *Pool {
	p := &Pool{}
	for _, opt := range opts {
		opt(p)
	}
	return p
}
```

## Functional options that can fail

```go
type Server struct {
	addr     string
	maxConns int
}

type ServerOption func(*Server) error

func WithMaxConns(n int) ServerOption {
	return func(s *Server) error {
		if n <= 0 {
			return fmt.Errorf("max conns must be positive, got %d", n)
		}
		s.maxConns = n
		return nil
	}
}

func NewServer(addr string, opts ...ServerOption) (*Server, error) {
	s := &Server{addr: addr, maxConns: 100}
	for _, opt := range opts {
		if err := opt(s); err != nil {
			return nil, err
		}
	}
	return s, nil
}
```

## Interfaces

```go
type Store interface {
	Get(ctx context.Context, id string) (*User, error)
	Put(ctx context.Context, u *User) error
}

type SQLStore struct {
	db *sql.DB
}

var _ Store = (*SQLStore)(nil)
```
