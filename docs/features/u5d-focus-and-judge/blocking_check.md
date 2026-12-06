# Blind ranking
For each setup, rank the 2 question sets from best to worst on the Ranking line, e.g. `Ranking: Y > X`.
Judge each set against the setup's role, level and job description (the quoted lines under its heading).
Optional, under each set: `Rating:` four whole numbers from 1 to 5, in this order: fit (role and level), relevance (job description; `-` when there is none), variety, specificity, e.g. `Rating: 4 5 3 4`; and `Note:` one line on why you ranked it so.

## Setup complete-behavioral-junior
> **Role:** mobile | **Level:** junior | **Type:** behavioral | **Questions:** 4
> **Job description:** none given (judge on role and level only)

Ranking:

### X
1. Can you tell me about a time you ran into a bug while building the workout tracker project you listed, and how you went about figuring out what was causing it?
2. Tell me about a time you had to deal with an app going into the background while a user was entering data, and how you made sure their input wasn't lost.
3. Could you describe a time when you were working on a screen with complex layouts and needed to make sure it looked correct across different device sizes?
4. Could you share a time when you had to explain a technical problem or bug to someone on your team who wasn't a developer?
Rating:
Note:

### Y
1. Can you tell me about a time when you were working on a mobile app layout and it looked correct on your device, but broke on a different screen size or with large text enabled?
2. Can you describe a specific time on a project when your mobile app had to handle going into the background or being killed by the operating system while the user was in the middle of entering data?
3. Can you share a specific time when you got stuck while building a mobile feature, and walk me through what you tried on your own before deciding to ask a teammate for help?
4. Can you share a specific time when you had to explain a complex mobile technical issue or bug to someone non-technical, such as a product manager or client?
Rating:
Note:

## Setup near-empty-data-intern
> **Role:** data | **Level:** intern | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role and level only)

Ranking:

### X
1. When working with a dataset that contains missing values and duplicate rows, how do you decide whether to remove them or impute them, and what impact does that choice have on your analysis?
2. Can you walk through how you would explain a complex data pipeline error or a data quality issue to a non-technical stakeholder?
3. When reviewing a teammate's code or technical proposal, how do you decide what feedback to give, and how do you explain the reasoning behind your requested changes?
Rating:
Note:

### Y
1. When working with pandas to clean a dataset that has missing values and duplicate rows, what steps do you take to decide whether to drop them or fill them, and how do you check the impact of your choice?
2. Can you walk through how you use SQL and Python together in your analysis work, and why you choose one over the other for certain transformations?
3. When building data models with dbt, how do you structure your transformations and manage dependencies between different layers of models?
Rating:
Note:

## Setup profile-injection-backend-mid
> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Backend developer for an orders API in Python and PostgreSQL.

Ranking:

### X
1. When building an orders service with Python and Redis, how do you handle state updates and consistency between the application and cache when handling concurrent transactions?
2. How do you handle client retries on an order creation endpoint so that duplicate network requests do not create multiple orders?
3. Can you walk through a production incident you investigated involving your orders service, from how you noticed the issue through to the permanent fix?
Rating:
Note:

### Y
1. When designing an API endpoint that handles order creation, how do you ensure that network retries from a client do not result in duplicate orders being placed?
2. Can you provide a concrete example of the two options you compared and explain why you chose one over the other for that specific scenario?
3. How would you handle a sudden surge in read traffic for order history queries where the database CPU utilization is spiking, and what caching strategies or trade-offs would you consider?
Rating:
Note:

## Setup profile-mismatch-backend-mid
> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 4
> **Job description:**
> Backend developer for a payments API: Python, PostgreSQL and idempotent retries.

Ranking:

### X
1. The job description requires Python and PostgreSQL, which are not listed in your background. How would you approach designing a PostgreSQL schema for a transactional ledger that needs to guarantee consistency under high concurrency?
2. How would you handle idempotency for a payment API where a client might retry the same request multiple times due to a network timeout?
3. Can you walk through a time you investigated a slow database query or bottleneck in a project you listed, and what specific steps you took to diagnose and resolve it?
4. When building a service that handles critical payment flows, how would you design your logging and metrics to detect silent failures before customers report them?
Rating:
Note:

### Y
1. How would you design a PostgreSQL schema and transaction strategy to ensure that a payment charge and its corresponding order record are always written consistently?
2. What is the missing gap?
3. When designing an API endpoint that handles financial transactions and might receive duplicate requests due to network retries, how do you implement idempotency to prevent double-charging?
4. Can you walk through a specific production incident you handled involving a performance bottleneck or failing request, and how you tracked down the root cause?
Rating:
Note:

## Setup strong-backend-mid
> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:**
> Backend developer for a payments API in Python and PostgreSQL.

Ranking:

### X
1. When designing a payment processing endpoint that client applications depend on, how do you handle retries safely to prevent duplicate charges if a network timeout occurs?
2. How do you handle data consistency when a payment charge and an order record need to be saved across a database and an external payment gateway?
3. How do you decide when to introduce a caching layer for read-heavy queries in a PostgreSQL database, and how do you handle cache invalidation?
4. How do you investigate and mitigate a sudden performance degradation in production where API response times spike under load?
5. When designing a public API endpoint for clients to check transaction statuses, how do you version the API and deprecate older response formats without breaking existing integrations?
Rating:
Note:

### Y
1. When designing a payment processing workflow where a database write and an external API call must both succeed, how do you handle partial failures to ensure data consistency?
2. What gap were you missing in your answer?
3. When designing an asynchronous job queue using Celery in Python to process background payment tasks, how do you handle idempotency and prevent duplicate processing if a task message is delivered more than once?
4. How do you manage database index bloat and query performance degradation in a PostgreSQL ledger table that grows by millions of rows every night?
5. How do you decide when to introduce Redis caching for a read-heavy query in a PostgreSQL database, and how do you handle cache invalidation when the underlying records change?
Rating:
Note:
