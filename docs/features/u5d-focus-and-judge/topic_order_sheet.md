# Blind ranking

For each setup, rank the 2 question sets from best to worst on the Ranking line, e.g. `Ranking: Y > X`.
Judge each set against the setup's role, level and job description (the quoted lines under its heading).
Optional, under each set: `Rating:` four whole numbers from 1 to 5, in this order: fit (role and level), relevance (job description; `-` when there is none), variety, specificity, e.g. `Rating: 4 5 3 4`; and `Note:` one line on why you ranked it so.

## Setup complete-behavioral-junior+resume

> **Role:** mobile | **Level:** junior | **Type:** behavioral | **Questions:** 4
> **Job description:** none given (judge on role, level and the résumé)
> **Résumé:** Kotlin, Swift, Flutter, SQLite, Mobile Developer Intern, gym-log

Ranking: Y > X

### X

1. Can you tell me about a time you fixed a crash report or bug during your mobile development intern experience, and how you went about tracking it down?
2. Can you describe a specific time you worked on shipping dark mode or another feature, and how you collaborated with others to handle review feedback?
3. Could you walk me through a specific instance from the workout tracker project you listed where you handled a technical challenge, and what steps you took yourself to resolve it?
4. Can you share a specific situation where you had to debug an issue in your offline sync feature, and what the final outcome was for the app?
   Rating:
   Note:

### Y

1. Can you tell me about a time you fixed a crash report during your internship, and how you tracked down the cause?
2. Tell me about a time you worked on a feature for your workout tracker project and had to handle a disagreement with someone or a change in requirements.
3. Can you describe a time when you received feedback on a pull request during your internship and how you handled incorporating those changes?
4. Tell me about a time you noticed an issue in an existing codebase that wasn't assigned to you, and how you decided whether to fix it or focus on your main task.
   Rating:
   Note:

## Setup long-history-backend-senior

> **Role:** backend | **Level:** senior | **Type:** technical | **Questions:** 10
> **Job description:**
> Senior backend engineer for a high-traffic marketplace. Python, PostgreSQL, Kafka, Kubernetes.

Ranking: X > Y

### X

1. When designing a high-traffic marketplace backend where order placement spikes unpredictably during flash sales, how would you ensure data consistency and system availability across your PostgreSQL database and Kafka message broker?
2. How would you approach designing a zero-downtime database migration strategy for a core table in PostgreSQL containing hundreds of millions of rows while actively serving live traffic?
3. How would you design a distributed caching layer to protect your PostgreSQL database from read spikes while ensuring data freshness across multiple service instances?
4. How would you design a Kafka event-streaming architecture to handle real-time inventory updates across multiple microservices without causing consumer lag during high-throughput sales events?
5. How would you design a Kubernetes-based autoscaling strategy for a backend service that experiences sudden, unpredictable CPU and I/O spikes without causing cascading failures upstream or downstream?
6. How would you design a rate-limiting and circuit-breaking strategy in your backend services to protect downstream dependencies from overload while maintaining graceful degradation for users?
7. How would you approach designing a multi-region data replication strategy for a PostgreSQL database in a high-traffic marketplace to maintain low latency read operations while handling consistency trade-offs during network partitions?
8. How would you design a distributed tracing and observability pipeline for a microservices architecture handling millions of requests per day to ensure rapid root-cause analysis during outages without creating excessive overhead?
9. How would you design a CI/CD pipeline and deployment strategy in Kubernetes for a large backend system to ensure zero-downtime releases and safe rollbacks when dealing with breaking changes in API contracts?
10. How would you approach designing a multi-tenancy isolation and resource governance model for a shared backend platform running on Kubernetes to prevent noisy neighbor issues while maximizing cluster utilization?
    Rating:
    Note:

### Y

1. When designing a high-traffic marketplace backend using Python and PostgreSQL, what strategies do you use to maintain database performance and consistency during traffic spikes?
2. In a high-throughput event-driven architecture using Kafka, how do you handle consumer lag and ensure message ordering when processing critical financial transactions?
3. When running Python microservices on Kubernetes in a high-traffic environment, how do you manage resource allocation and autoscaling to handle unpredictable load spikes while controlling infrastructure costs?
4. How would you design a caching strategy for a high-traffic marketplace product catalog to reduce PostgreSQL load while preventing cache stampedes during flash sales?
5. When migrating a monolithic database schema in PostgreSQL to support a new microservices boundary without downtime, how do you manage dual-writes and data synchronization safely?
6. When scaling a Kafka-based event-driven architecture to handle peak marketplace activity, what strategies do you use for partitioning and consumer group rebalancing to minimize processing latency?
7. When deploying Python microservices on Kubernetes, how do you manage rolling updates and dependency changes between services without causing downtime or cascading failures?
8. When designing a distributed locking mechanism across multiple Python microservices to prevent double-charging during simultaneous checkout attempts, what storage backend and consensus approach would you choose, and what are the failure modes of that approach?
9. When mentoring engineers on designing resilient asynchronous workers in Python, what principles do you emphasize for handling idempotency and poison messages in distributed queues?
10. When refactoring legacy Python services that lack comprehensive unit tests and automated documentation, how do you plan and execute the refactoring safely while maintaining delivery velocity?
    Rating:
    Note:

## Setup long-job-description-frontend-junior

> **Role:** frontend | **Level:** junior | **Type:** technical | **Questions:** 5
> **Job description:**
> About us: we are a small team building a booking platform for independent fitness studios. Thousands of studios use us to manage classes, memberships and payments, and their members book through our web app and our white-label mobile web pages. The role: you will join the customer-facing web team of six engineers and one designer. You will build and maintain booking flows, the member account area and the studio dashboard. Our stack is TypeScript, React, Next.js, React Query and Tailwind, with Playwright for end-to-end tests and Storybook for components. Accessibility matters to us: many members book on older phones, so performance on slow networks is part of every feature. What we expect: one to two years of professional experience with React and TypeScript, comfort writing tests, curiosity about how the API works behind the screens, and clear written communication, because we work across three time zones. Nice to have: experience with payment forms, internationalisation or design systems. We offer remote work, a learning budget and four weeks of holiday.

Ranking: X > Y

### X

1. When building a feature in React that relies on data fetched from an API, how do you typically structure your components and handle loading, error, and success states?
2. When working with a shared component library like Storybook in a Next.js project, how do you ensure that components remain accessible and usable on older mobile devices?
3. When you join a team that uses TypeScript across a Next.js and React Query stack, how do you approach sharing and typing data models between the client and the API?
4. When you receive code review feedback on a pull request that points out a performance bottleneck or an accessibility issue in your React components, how do you investigate and address it?
5. When building a multi-step booking flow that requires persisting state across page reloads without overwhelming the backend, how would you decide what data to store in local storage versus URL parameters?
   Rating:
   Note:

### Y

1. When building a multi-step booking flow in React, how do you manage and preserve the form state if a user accidentally navigates away and comes back?
2. When fetching data from an API in a React component using React Query, how do you handle loading states and error states for the user?
3. When you join an existing Next.js project and need to track down a performance bottleneck in a page that loads slowly, where do you start looking and what tools do you use?
4. When writing automated tests for a component using Playwright or a similar tool, how do you decide what to test versus what to mock?
5. When you receive code review feedback on a pull request about component accessibility, how do you verify and fix the issue before asking for a re-review?
   Rating:
   Note:

## Setup long-job-description-frontend-junior+resume

> **Role:** frontend | **Level:** junior | **Type:** technical | **Questions:** 5
> **Job description:**
> About us: we are a small team building a booking platform for independent fitness studios. Thousands of studios use us to manage classes, memberships and payments, and their members book through our web app and our white-label mobile web pages. The role: you will join the customer-facing web team of six engineers and one designer. You will build and maintain booking flows, the member account area and the studio dashboard. Our stack is TypeScript, React, Next.js, React Query and Tailwind, with Playwright for end-to-end tests and Storybook for components. Accessibility matters to us: many members book on older phones, so performance on slow networks is part of every feature. What we expect: one to two years of professional experience with React and TypeScript, comfort writing tests, curiosity about how the API works behind the screens, and clear written communication, because we work across three time zones. Nice to have: experience with payment forms, internationalisation or design systems. We offer remote work, a learning budget and four weeks of holiday.
> **Résumé:** JavaScript, React, CSS, Jest, Figma, IndexedDB, Service Workers, Frontend Intern, study-buddy

Ranking: X > Y

### X

1. When building a feature in React, how do you decide when to extract a piece of UI into a reusable component versus keeping it inside the parent?
2. How would you approach writing unit tests for a React component that relies on asynchronous data fetching?
3. When you need to style a component that requires different layouts for mobile and desktop screens, how do you structure your CSS approach?
4. When building a web application that needs to load reliably on older mobile devices over slow networks, what strategies do you consider for managing performance?
5. When working on a feature that involves handling user input and saving state, how do you go about validating that state before sending it to an API?
   Rating:
   Note:

### Y

1. When building a feature in React like the flashcard app you listed, how do you decide when to lift state up versus keeping it local to a component?
2. When working with asynchronous data or component state, how do you handle side effects in React without causing unnecessary re-renders or bugs?
3. Can you walk me through how you would set up and write a test in Jest for a component that fetches data when it mounts?
4. When building a responsive user interface with CSS, how do you approach styling elements so they adapt cleanly to different screen sizes and devices?
5. When building a component that needs to remain accessible to all users, what steps do you take during development to ensure it meets keyboard navigation and screen reader requirements?
   Rating:
   Note:

## Setup near-empty-data-intern+resume

> **Role:** data | **Level:** intern | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role, level and the résumé)
> **Résumé:** SQL, Python, pandas, dbt, DuckDB, bike-share-analysis

Ranking: Y > X

### X

1. When working with a dataset too large to fit comfortably in your computer's memory using pandas, what strategies would you use to process and analyze the data efficiently?
2. In the bike-share project you listed, how did you handle data cleaning steps such as missing values or formatting inconsistencies before running your analysis?
3. Since you listed SQL alongside Python and pandas, how would you decide whether to perform a heavy aggregation using SQL in your database or load the data into pandas to do it in memory?
   Rating:
   Note:

### Y

1. When working with large datasets in pandas like the trip data in your bike-share project, how do you handle memory constraints when operations cause high memory usage?
2. In the context of writing modular data transformations using tools like dbt, how would you structure models to handle incremental updates rather than full table refreshes every time?
3. When designing a SQL query or transformation that aggregates millions of rows, what factors do you consider to ensure the execution remains efficient as the dataset grows?
   Rating:
   Note:

## Setup notes-designer-mid

> **Role:** designer | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Product designer for a budgeting app used by first-time earners. You turn product goals into user flows and screens, run quick usability tests with real users, and check with engineers what can ship this quarter. You write the words in forms and error messages, and you track whether a redesign improved sign-up completion. Figma and a portfolio with research behind the decisions are required.

Ranking: Y > X

### X

1. When designing a user flow for a complex feature like budgeting setup, how do you decide what goes on a single screen versus being broken down into a multi-step wizard?
2. Walk me through a specific usability test you ran where the results completely surprised you, and how you changed your design based on what you observed.
3. When collaborating with engineers to figure out what can ship within a tight quarterly deadline, how do you handle scoping down a design while protecting the core user experience?
   Rating:
   Note:

### Y

1. Walk me through a time when a user flow you designed for an onboarding or sign-up experience conflicted with technical constraints from engineering, and how you resolved it while protecting the user experience.
2. Can you walk me through how you run quick usability tests on a low-fidelity flow before handing anything over to engineers?
3. How do you track and measure whether a specific screen redesign actually improved task completion or user understanding after it ships?
   Rating:
   Note:

## Setup notes-devops-senior

> **Role:** devops | **Level:** senior | **Type:** technical | **Questions:** 3
> **Job description:**
> Senior DevOps engineer for a payments platform on AWS. You own the CI/CD pipelines with safe rollback, manage infrastructure with Terraform, run our Kubernetes clusters and set up the alerts on-call relies on. You lead the response when production breaks for no obvious reason and keep backups and access controls audit-ready. 6+ years running production systems.

Ranking: X > Y

### X

1. When designing a CI/CD pipeline for a multi-tenant payment system that requires zero-downtime deployments and automated safe rollbacks, how do you handle schema migrations in databases alongside rolling updates of the application services?
2. How do you structure your Terraform code and state management to safely handle infrastructure changes across multiple AWS accounts and environments without risking blast-radius leakage?
3. When establishing an observability strategy for Kubernetes clusters in a payments platform, how do you design your alerting thresholds and telemetry pipelines to ensure actionable on-call pages while avoiding alert fatigue from transient network issues?
   Rating:
   Note:

### Y

1. How would you design a zero-downtime CI/CD deployment pipeline on AWS for a high-volume payments API running on Kubernetes that ensures automatic rollback if downstream dependencies start failing post-release?
2. How do you structure your Terraform modules and state management to safely coordinate infrastructure changes across multiple dependent microservices without causing state locking conflicts or cascading outages?
3. How would you design an observability and alerting strategy for an on-call rotation that minimizes alert fatigue while ensuring critical payment platform anomalies are caught immediately without relying on false-positive-prone thresholds?
   Rating:
   Note:

## Setup notes-fullstack-mid

> **Role:** fullstack | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Full-stack engineer for our clinic booking product. You will build features across a Next.js front end and a Python API: patients pick a slot, pay a deposit and get reminders. You agree request and response shapes with the mobile team, add login with roles for staff and patients, write tests for each feature and ship it behind a flag. 3+ years with React and a server-side language; PostgreSQL experience is a plus.

Ranking: X > Y

### X

1. When designing a database schema for a booking system in PostgreSQL, how would you prevent double-booking the same clinic slot when multiple users attempt to reserve it at the exact same time?
2. When building a Next.js front end that communicates with a Python API, how do you manage and synchronize server state between the client and backend, and what trade-offs do you consider when deciding whether to fetch data on the server versus the client?
3. When adding a new feature that requires changes to both the Next.js front end and the Python API, how do you handle backward compatibility and versioning so that existing mobile clients or older browser sessions do not break when you ship updates?
   Rating:
   Note:

### Y

1. When building a booking flow where a patient selects a slot and pays a deposit, how do you handle concurrency to ensure two users cannot book the exact same time slot simultaneously?
2. Working with a Python API and a PostgreSQL database, how would you design the database schema and query strategy to ensure fast lookups for available clinic slots across multiple calendars?
3. When integrating a Next.js front end with a Python API, how do you handle end-to-end testing and feature flag rollouts for a new booking feature without disrupting existing users?
   Rating:
   Note:

## Setup notes-mobile-mid

> **Role:** mobile | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> React Native developer for a field-inspection app used on construction sites with patchy signal. Inspectors fill forms and take photos offline; the app syncs when they are back online. You will improve start-up time and battery use, roll out releases in stages and track crashes after each release. 3+ years building iOS and Android apps.

Ranking: X > Y

### X

1. When building a React Native application that needs to operate reliably offline in areas with patchy signal, what architecture or local storage strategy would you choose for syncing form data and photos, and what are the trade-offs of that approach?
2. How would you approach profiling and improving cold start-up time and memory usage in a React Native application on lower-end Android devices?
3. How would you design a staged rollout and crash-monitoring strategy for releasing a new version of the app to production while ensuring you can catch and debug native crashes early?
   Rating:
   Note:

### Y

1. When building an offline-first mobile app that handles large media files like inspection photos, what strategy would you use to manage local storage constraints and ensure reliable synchronization when connectivity returns?
2. How would you approach profiling and improving the startup time of a React Native application on lower-end Android devices?
3. When rolling out a new release of a mobile app in stages to a large user base, how do you monitor crash rates and determine whether to halt the rollout or proceed?
   Rating:
   Note:

## Setup notes-qa-junior

> **Role:** qa | **Level:** junior | **Type:** technical | **Questions:** 3
> **Job description:**
> Junior QA tester for a food-delivery web and mobile app. You will write test cases for new features, check orders through the API with Postman and confirm the data in the database with SQL, retest fixes on Android, iOS and the browser, and write bug reports developers can reproduce. 1 year of manual testing; Jira experience is a plus.

Ranking: X > Y

### X

1. When you find a bug during manual testing, what details do you include in the bug report so a developer can reproduce it successfully?
2. When testing a new order feature in a food-delivery app, how do you use Postman and SQL together to verify that an order was placed correctly?
3. When retesting a bug fix that was reported on both the web browser and the Android app, how do you verify the fix across both environments before signing off?
   Rating:
   Note:

### Y

1. When you are writing test cases for a new feature in the food-delivery app, how do you decide which scenarios to test first, and which ones to leave out if you are short on time?
2. Suppose you test a fix for an issue where the checkout button on Android sometimes does not respond, but you cannot reproduce the bug yourself; how do you investigate this with the tools you have and write a report the developer can act on?
3. If a test case passes in your web browser during manual testing, but the order data stored in the database afterwards is incorrect, how would you use SQL to investigate the mismatch and document your findings for the team?
   Rating:
   Note:

## Setup strong-backend-mid

> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:**
> Backend developer for a payments API in Python and PostgreSQL.

Ranking: X > Y

### X

1. When designing a RESTful API endpoint for processing payments in Python, how do you handle idempotency to prevent duplicate charges when network retries occur?
2. When dealing with concurrent requests arriving at a PostgreSQL database for the same payment transaction, how do you prevent race conditions that could lead to double-charging?
3. Imagine a payments worker service in Python that processes items from a message queue; how would you design this service to handle graceful shutdowns without losing jobs or leaving payments in an ambiguous state?
4. An API endpoint that queries PostgreSQL is fast in testing but experiences high latency under heavy production load, and you suspect an indexing or query execution plan issue; how would you investigate and resolve it?
5. When migrating a large PostgreSQL database table used by a live payments service to add a new nullable column with a default value, how do you perform the migration without causing downtime or table locks?
   Rating:
   Note:

### Y

1. When designing a RESTful API endpoint that processes financial transactions in Python, how do you ensure that a client retrying a failed request due to a network timeout does not accidentally process the same payment twice?
2. When working with PostgreSQL for high-volume transaction processing, how do you approach database indexing strategy for tables that experience heavy concurrent writes alongside frequent read queries?
3. How would you design a rate-limiting middleware for a Python-based API service to protect backend endpoints from being overwhelmed by a single client, and where would you store the state in a distributed environment?
4. When an intermittent bug occurs in a Python backend service under production load that cannot be easily reproduced in a staging environment, what debugging steps and tools do you use to diagnose the root cause?
5. When migrating a large PostgreSQL database schema with zero downtime for an active payments application, how do you manage rolling out breaking database changes across multiple service deployments?
   Rating:
   Note:

## Setup strong-backend-mid+resume

> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:**
> Backend developer for a payments API in Python and PostgreSQL.
> **Résumé:** Python, PostgreSQL, Redis, Celery, Docker, Backend Engineer, ledger-sync

Ranking: Y > X

### X

1. When designing a payments API in Python, how would you handle database concurrency to prevent double-charging a user if two identical requests arrive simultaneously?
2. In the context of the refunds service you listed, how did you implement the retry queue to handle transient failures without overwhelming downstream dependencies?
3. When working with PostgreSQL for payment records, what strategies do you use for indexing large tables to keep query performance high as data volume grows?
4. When using Redis and Celery for asynchronous processing in a project you listed, how do you handle task idempotency and avoid duplicate processing if a message is delivered twice?
5. When containerizing your Python services using Docker, how do you handle configuration management securely across different deployment environments?
   Rating:
   Note:

### Y

1. In the refunds service you listed, how did you design the retry queue to handle transient failures without processing the same refund twice?
2. How do you structure your PostgreSQL tables and indexes to maintain fast write and read performance as payment transaction data grows into hundreds of millions of rows?
3. When using Celery for background tasks in a high-volume payment system, how do you handle task idempotency and ensure that network partitions or worker restarts do not result in duplicate actions?
4. When synchronizing payment records against external bank statements, how do you handle discrepancies where a transaction exists in one system but not the other?
5. When running containerized backend services with Docker in production, what strategy do you use for rolling updates and health checks to ensure zero downtime during a deployment?
   Rating:
   Note:

## Setup strong-backend-mid-no-jd+resume

> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:** none given (judge on role, level and the résumé)
> **Résumé:** Python, PostgreSQL, Redis, Celery, Docker, Backend Engineer, ledger-sync

Ranking: Y > X

### X

1. When designing a reconciliation job like the nightly ledger synchronization project you listed, what trade-offs do you consider between processing records sequentially versus concurrently, and how do you handle partial failures?
2. When building the retry queue for the refunds service you listed, how do you handle idempotency to ensure failed operations are not accidentally processed twice?
3. When using Celery for background tasks in your backend work, how do you manage task state and ensure reliability if a worker crashes mid-execution?
4. When managing relational data in PostgreSQL for your backend services, how do you approach database schema migrations and zero-downtime deployments for breaking changes?
5. When containerizing a Python backend application with Docker for production, how do you approach optimizing the image size and layer caching while maintaining security best practices?
   Rating:
   Note:

### Y

1. In the refunds service you built, how did you design the retry queue to handle transient failures without overwhelming downstream systems?
2. When designing your ledger-sync project for nightly reconciliation, how did you handle large volumes of payment records while keeping memory usage stable in Python?
3. How would you approach designing a caching layer with Redis for high-throughput read requests while handling cache invalidation when the underlying PostgreSQL data changes?
4. When building a containerized service with Docker that relies on a PostgreSQL database, how do you handle database migrations safely during deployment to avoid downtime or schema conflicts across multiple running instances?
5. When scaling a Celery task queue to process background jobs across multiple worker nodes, how would you prevent duplicate task execution if a worker loses connection while processing a job?
   Rating:
   Note:
