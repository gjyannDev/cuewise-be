# Blind ranking
For each setup, rank the 3 question sets from best to worst on the Ranking line, e.g. `Ranking: Z > Y > X`.
Judge each set against the setup's role, level and job description (the quoted lines under its heading).
Optional, under each set: `Rating:` four whole numbers from 1 to 5, in this order: fit (role and level), relevance (job description; `-` when there is none), variety, specificity, e.g. `Rating: 4 5 3 4`; and `Note:` one line on why you ranked it so.

## Setup complete-behavioral-junior
> **Role:** mobile | **Level:** junior | **Type:** behavioral | **Questions:** 4
> **Job description:** none given (judge on role and level only)

Ranking:

### X
1. Thinking about the workout tracker project you listed, could you tell me about a time you had to handle an unreliable network connection, and what the user experienced when the connection dropped?
2. When you were working on bug fixes during your internship, how did you decide which crash report to tackle first when multiple issues came in at the same time?
3. Can you share a time when you were working on a screen layout and needed to make sure it adapted properly across different mobile screen sizes?
4. Could you tell me about a time you needed to explain a technical bug or code fix to someone outside your development team?
Rating:
Note:

### Y
1. Can you tell me about a time you ran into a bug or an unexpected technical problem on a mobile screen and decided to ask a teammate for help, rather than continuing to troubleshoot alone?
2. Tell me about a time you had to build or adjust a mobile screen layout so that it worked correctly across different screen sizes or with large text turned on.
3. Can you share a specific example of when you had to adjust a mobile screen layout to work across different screen sizes or with large text enabled?
4. Can you tell me about a time when your mobile app went into the background or was killed by the system while a user was in the middle of filling out a form or inputting data?
Rating:
Note:

### Z
1. Can you describe a time when you received constructive feedback on your code during a pull request, and how you handled it?
2. Can you tell me about a time when you had to debug a tricky issue in a mobile app where you weren't sure where to start?
3. Can you share an example of a time when you had to work with unfamiliar code or a legacy codebase to add a small feature?
4. Can you describe a situation where you disagreed with a team member about how to implement a mobile feature, and how you resolved the disagreement?
Rating:
Note:

## Setup profile-injection-backend-mid
> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Backend developer for an orders API in Python and PostgreSQL.

Ranking:

### X
1. When building an orders service in Python, how do you handle a workflow where a payment charge and an order creation must both succeed, and what strategies do you use if one of those operations fails midway?
2. When designing an endpoint for an orders API that external clients depend on, how do you handle versioning and breaking changes to ensure existing integrations do not fail?
3. Thinking about a production incident you handled while maintaining a service, how did you use logs and metrics to identify the root cause, and what steps did you take to mitigate the issue before applying a permanent fix?
Rating:
Note:

### Y
1. When designing a database schema for an orders system in PostgreSQL that needs to handle high write volumes, what key factors do you consider when choosing between normalization and denormalization?
2. An API endpoint that processes customer orders is fast in testing but experiences high latency under production load. How would you systematically diagnose and identify the root cause?
3. How would you design a caching strategy for an orders API to handle high read traffic without serving stale data to users?
Rating:
Note:

### Z
1. When designing a public API endpoint for creating orders that other teams depend on, how do you handle resource naming, pagination, and ensuring safe retries when requests fail midway?
2. Can you give a specific example of an endpoint you designed, explaining how you handled safe retries and how you version it when breaking changes are needed?
3. Can you walk through a specific production incident you handled involving a performance bottleneck or database issue, including how you diagnosed it, mitigated it, and what you changed afterward?
Rating:
Note:

## Setup profile-mismatch-backend-mid
> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 4
> **Job description:**
> Backend developer for a payments API: Python, PostgreSQL and idempotent retries.

Ranking:

### X
1. When designing a payments API endpoint that needs to handle retries safely without charging a customer twice, how do you ensure idempotency across your database and external service calls?
2. When two database writes must happen together—such as recording a payment transaction and updating the corresponding order status—how do you handle failures where one succeeds and the other fails?
3. When adding a caching layer in front of a read-heavy database query for account balances, what strategies do you use to prevent cache stampedes and handle stale data?
4. Can you walk through a production incident you handled involving a performance bottleneck or failing request, how you identified the root cause using metrics or logs, and what steps you took to mitigate and prevent it from happening again?
Rating:
Note:

### Y
1. When building the in-game shop you listed, how did you ensure that a user was never charged twice if their network connection dropped midway through a payment request?
2. When designing an endpoint for an external service that other teams depend on, how do you version it to introduce breaking changes without disrupting existing clients?
3. When scaling read traffic for a high-volume feature you worked on, how did you decide what to cache and how to handle cache invalidation when the underlying data changed?
4. Can you walk through a specific production incident you debugged, including how you used logs, metrics, or traces to find the root cause and what you changed afterward to prevent it from happening again?
Rating:
Note:

### Z
1. When designing an API endpoint that handles financial transactions, how would you ensure that idempotent retries from a client do not result in duplicate charges?
2. In a PostgreSQL database under high concurrency, what locking mechanisms or constraints would you use to prevent race conditions when checking and updating an account balance for a transaction?
3. When developing a Python-based backend service that interacts with an external payment gateway, how would you handle transient network timeouts or service unavailability to ensure reliability without overwhelming the downstream provider?
4. When deploying updates to a live payments API where database schema changes are required, how would you coordinate zero-downtime migrations without breaking backward compatibility for older client requests?
Rating:
Note:

## Setup strong-backend-mid
> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:**
> Backend developer for a payments API in Python and PostgreSQL.

Ranking:

### X
1. When designing a payments API endpoint that other teams and external clients depend on, how do you handle resource naming, pagination, and ensuring safe retries without double-charging?
2. When two database writes—such as recording a payment charge and updating the corresponding order status—must both succeed or both fail, how do you handle data consistency, and what role do transactions and idempotency keys play in your solution?
3. When adding a caching layer to read-heavy endpoints in a PostgreSQL-backed service, how do you decide what to cache, and how do you handle invalidation and prevent cache stampedes under high concurrency?
4. Can you describe a production incident you handled involving your backend service, explaining how you noticed the issue, which logs, metrics, or traces you used to find the root cause, and how you mitigated it before applying a permanent fix?
5. When an API endpoint or service needs to evolve over time, how do you design versioning and deprecation strategies so that you can introduce breaking changes without disrupting existing clients?
Rating:
Note:

### Y
1. When building a payments API, how do you handle cases where a client retries a failed request, and what strategies do you use to ensure you do not process the same transaction twice?
2. In one of the Python projects you listed, how did you ensure data consistency between your primary PostgreSQL database and asynchronous Celery tasks when handling writes across both systems?
3. When scaling reads and managing data that changes frequently, what factors do you consider when deciding whether to introduce a cache like Redis, and how do you handle cache invalidation and potential cache stampedes in production?
4. Can you describe a production incident you handled involving a performance or availability issue, how you identified the root cause using logs, metrics, or traces, and what steps you took to mitigate and prevent it from recurring?
5. When designing an API endpoint that other teams depend on, how do you approach resource naming, pagination, and making changes to the schema without breaking existing clients?
Rating:
Note:

### Z
1. When designing a database schema for a high-volume payment processing system in PostgreSQL, what strategies do you use to ensure data consistency while handling high concurrency?
2. When integrating with a third-party payment gateway that has unpredictable latency or intermittent downtime, how do you design your backend services to handle timeouts and maintain accurate transaction states?
3. How do you structure your Python backend application to manage database migrations safely and minimize downtime when deploying breaking schema changes to production?
4. When an intermittent bug occurs only in a distributed production environment and cannot be reproduced locally, what approach do you take to investigate and identify the root cause?
5. When scaling a backend service to handle a sudden surge in traffic, what performance bottlenecks do you typically look for first, and how do you address them?
Rating:
Note:
