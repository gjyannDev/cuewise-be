# Blind ranking

For each setup, rank the 3 question sets from best to worst on the Ranking line, e.g. `Ranking: Z > Y > X`.
Judge each set against the setup's role, level and job description (the quoted lines under its heading).
Optional, under each set: `Rating:` four whole numbers from 1 to 5, in this order: fit (role and level), relevance (job description; `-` when there is none), variety, specificity, e.g. `Rating: 4 5 3 4`; and `Note:` one line on why you ranked it so.

## Setup complete-behavioral-junior+resume

> **Role:** mobile | **Level:** junior | **Type:** behavioral | **Questions:** 4
> **Job description:** none given (judge on role, level and the résumé)
> **Résumé:** Kotlin, Swift, Flutter, SQLite, Mobile Developer Intern, gym-log

Ranking: X > Y > Z

### X

1. Can you tell me about a time you fixed a crash report during your mobile developer internship, and how you went about identifying and resolving the issue?
2. Can you describe a situation where you had to implement a feature, such as dark mode during your internship, and how you worked with existing code to get it done?
3. Can you share an example from your work on the workout tracker project where you had to decide between different approaches for handling local data, and how you made that choice?
4. Can you tell me about a time you had to deal with a disagreement or conflicting feedback while working on a mobile app feature?
   Rating:
   Note:

### Y

1. Can you tell me about a time you fixed a crash report or bug during your internship, and how you went about tracking it down?
2. Could you walk me through how you handled implementing offline sync in your workout tracker project, specifically how you decided to handle potential data conflicts when reconnecting?
3. Can you share an experience from your mobile development work where you had to collaborate with someone else, such as a reviewer or teammate, to resolve a disagreement over code implementation?
4. Can you describe a situation where you had to quickly learn or adopt a new tool or framework for a mobile project, and how you managed that learning curve?
   Rating:
   Note:

### Z

1. Can you tell me about a time during your internship when you had to track down and fix a crash report, and how you approached investigating it?
2. In the workout tracker project you listed, how did you handle data syncing when the device went offline, and what led you to choose that particular approach?
3. Can you share an example of a time when you received feedback on your code during a pull request or code review, and how you handled it?
4. When building a new feature with Swift or Kotlin, how do you decide between writing unit tests for your logic versus relying on manual testing, and how did you apply that in your past work?
   Rating:
   Note:

## Setup long-job-description-frontend-junior+resume

> **Role:** frontend | **Level:** junior | **Type:** technical | **Questions:** 5
> **Job description:**
> About us: we are a small team building a booking platform for independent fitness studios. Thousands of studios use us to manage classes, memberships and payments, and their members book through our web app and our white-label mobile web pages. The role: you will join the customer-facing web team of six engineers and one designer. You will build and maintain booking flows, the member account area and the studio dashboard. Our stack is TypeScript, React, Next.js, React Query and Tailwind, with Playwright for end-to-end tests and Storybook for components. Accessibility matters to us: many members book on older phones, so performance on slow networks is part of every feature. What we expect: one to two years of professional experience with React and TypeScript, comfort writing tests, curiosity about how the API works behind the screens, and clear written communication, because we work across three time zones. Nice to have: experience with payment forms, internationalisation or design systems. We offer remote work, a learning budget and four weeks of holiday.
> **Résumé:** JavaScript, React, CSS, Jest, Figma, IndexedDB, Service Workers, Frontend Intern, study-buddy

Ranking: Z > X > Y

### X

1. In the flashcard web app project you listed, how did you handle state management between React and the offline storage?
2. When building the settings pages you mentioned from your internship, how did you structure your components and handle form state as requirements changed?
3. When you are writing tests in Jest for a React component, how do you decide what to mock versus what to render with the actual implementation?
4. When you use React, how do you approach keeping a UI responsive on slower mobile devices when rendering large lists of items?
5. When you are working with an existing codebase and need to track down a bug reported by a user, what steps do you take to isolate the issue in the frontend?
   Rating:
   Note:

### Y

1. When building user interfaces in React, how do you manage component styling and ensure it stays maintainable as an application grows?
2. When developing a React application with TypeScript, how do you handle data fetching and server state caching in your components?
3. How would you approach testing a React component and its interactions in a project you listed?
4. When building a feature that involves user input, how do you verify its reliability and correctness through end-to-end testing?
5. When building a web application that needs to load reliably on older mobile devices over slow networks, what strategies would you use to improve performance?
   Rating:
   Note:

### Z

1. When building the settings pages in your internship, how did you structure your components and handle local state when a user updated their preferences?
2. When building your flashcard web app that works offline, how did you handle state synchronization when data was saved to IndexedDB while the network connection dropped?
3. When developing a React application with a component library, how would you approach structuring Tailwind utility classes to keep styles maintainable across a large team?
4. When building a Next.js application that needs to load quickly on older mobile devices, how would you approach optimizing performance and data fetching for the initial page load?
5. When writing automated end-to-end tests for a user registration flow, how would you decide what to mock versus what to run against the real backend?
   Rating:
   Note:

## Setup near-empty-data-intern+resume

> **Role:** data | **Level:** intern | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role, level and the résumé)
> **Résumé:** SQL, Python, pandas, dbt, DuckDB, bike-share-analysis

Ranking: Z > Y > X

### X

1. When writing a SQL query to join two large tables, how do you decide between using a join and a subquery, and what factors affect the performance of your choice?
2. When using pandas to transform dataframes in Python, how do you handle memory limitations when working with datasets that are larger than your available RAM?
3. When building a data transformation pipeline, how do you ensure that your code remains easy to maintain and test as the transformation logic grows in complexity?
   Rating:
   Note:

### Y

1. When working with a library like pandas for data analysis on larger datasets, what memory management considerations do you keep in mind, and how might you optimize performance when loading and processing tabular data?
2. Thinking about the dbt models you listed, how do you structure incremental models versus full refreshes to balance query performance and data freshness?
3. Imagine you are writing a SQL query that joins a large transaction table with a smaller reference table, but the query is running significantly slower than expected; how would you investigate the execution plan to identify and fix the bottleneck?
   Rating:
   Note:

### Z

1. In the bike-share analysis project you listed, how did you handle missing or malformed records while processing the trip data with pandas?
2. In the Python and SQL skills you listed, what is the difference between a left join and an inner join, and when would you choose one over the other in a data pipeline?
3. Since dbt is listed in your profile, how would you approach debugging a failing test or model in a transformation pipeline?
   Rating:
   Note:

## Setup strong-backend-mid+resume

> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:**
> Backend developer for a payments API in Python and PostgreSQL.
> **Résumé:** Python, PostgreSQL, Redis, Celery, Docker, Backend Engineer, ledger-sync

Ranking: X > Z > Y

### X

1. When designing a payment processing pipeline in Python, how would you handle idempotency to prevent duplicate charges if a client retries a failed request?
2. In a project you listed that involves nightly reconciliation, how do you handle locking and concurrency in PostgreSQL when large volumes of payment records are processed simultaneously?
3. When using Celery for asynchronous processing, how do you handle task failures and ensure that state is kept consistent in PostgreSQL if a worker crashes mid-execution?
4. When running a service in Docker that connects to PostgreSQL and Redis, how do you handle configuration management and graceful shutdowns during a deployment?
5. When scaling a payments API to handle spikes in traffic, how would you design a caching layer with Redis to reduce load on PostgreSQL without introducing data consistency issues?
   Rating:
   Note:

### Y

1. In the refunds service you built, how did you handle failures when calling an external payment gateway that didn't respond?
2. When designing a task retry queue with Celery for payment processing, how do you prevent duplicate charges if a task runs twice due to a network timeout?
3. How would you approach designing a data retention and archiving strategy for a PostgreSQL database that grows quickly from high-volume payment transactions?
4. When managing state in a distributed system where multiple workers might attempt to process the same reconciliation job simultaneously, how do you coordinate them using Redis?
5. When building a containerized backend service with Docker, what steps do you take to secure sensitive credentials and configuration data in production?
   Rating:
   Note:

### Z

1. In the refunds service role you listed, how did you handle edge cases where a payment gateway failed to respond during a retry?
2. Looking at the Python and PostgreSQL skills you listed, how do you handle connection pool exhaustion when high concurrency spikes hit the database?
3. In the ledger-sync project you listed, how did you design the data storage and query strategy to handle large volumes of payment records during reconciliation?
4. Since you listed Redis alongside Python and PostgreSQL, how would you design a rate limiter using Redis for a high-traffic payments API?
5. When designing a system that uses Docker and Celery for background processing, how do you handle task failures and ensure idempotency across retries?
   Rating:
   Note:

## Setup strong-backend-mid-no-jd+resume

> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:** none given (judge on role, level and the résumé)
> **Résumé:** Python, PostgreSQL, Redis, Celery, Docker, Backend Engineer, ledger-sync

Ranking: Y > Z > X

### X

1. When building the refunds service you listed, how did you handle edge cases where the payment gateway was down or timed out while processing a transaction?
2. When you built the retry queue for that refunds service, what determined the backoff strategy and how did you prevent duplicate processing if a request timed out halfway?
3. Looking at your ledger-sync project, how did you design the database queries and indexing to handle the nightly volume without impacting daytime traffic?
4. Since you list Redis and Celery among your skills, how would you design a distributed rate limiter for an API using Redis, and what trade-offs did you consider between different sliding window approaches?
5. For a PostgreSQL database experiencing slow queries due to high concurrent write traffic, what isolation level and indexing strategies would you evaluate to maintain performance?
   Rating:
   Note:

### Y

1. In the ledger reconciliation project you listed, how did you handle data consistency between PostgreSQL and external bank records when the nightly job encountered partial failures?
2. When using Celery for background tasks alongside PostgreSQL, how do you prevent duplicate processing if a task worker crashes and retries while updating state?
3. How would you design a caching layer with Redis to protect PostgreSQL from read spikes on historical ledger data, and what challenges would you anticipate with cache invalidation?
4. When containerizing a Python backend service with Docker, how do you manage dependencies and build times for production deployments?
5. For a Python application handling high concurrency, how do you decide when to use asynchronous frameworks versus multi-processing for CPU-bound tasks?
   Rating:
   Note:

### Z

1. When designing a reconciliation pipeline like the ledger-sync project you listed, how do you handle partial failures or retries so that records aren't processed twice?
2. How do you structure your database schema and indexing strategy in PostgreSQL to ensure high write throughput for a refunds service?
3. When using Redis and Celery to manage asynchronous tasks in a backend system, how do you prevent race conditions or duplicate execution when multiple workers pick up the same job?
4. When packaging a Python backend service and its dependencies with Docker, how do you manage container image size and security vulnerabilities during the build process?
5. When migrating an existing database schema in production without downtime, how do you handle running schema changes alongside active application instances?
   Rating:
   Note:
