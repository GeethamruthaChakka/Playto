### Nested Comments
Adjacency list model with parent reference.
Comments are prefetched and serialized recursively to avoid N+1 queries.

### Leaderboard
Karma is calculated dynamically using Like records created in the last 24 hours.
No daily karma is stored.

### AI Audit
AI initially suggested caching daily karma, which violated constraints.
I corrected this by using timestamp-filtered aggregation.
