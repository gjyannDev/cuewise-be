# Blind ranking

For each setup, rank the 2 question sets from best to worst on the Ranking line, e.g. `Ranking: Y > X`.
Judge each set against the setup's role, level and job description (the quoted lines under its heading).
Optional, under each set: `Rating:` four whole numbers from 1 to 5, in this order: fit (role and level), relevance (job description; `-` when there is none), variety, specificity, e.g. `Rating: 4 5 3 4`; and `Note:` one line on why you ranked it so.

## Setup complete-behavioral-junior

> **Role:** mobile | **Level:** junior | **Type:** behavioral | **Questions:** 4
> **Job description:** none given (judge on role and level only)

Ranking: X > Y

### X

1. Can you describe a time when you were working on a mobile app layout that looked fine on your development device, but broke on a different screen size or with large accessibility text enabled?
2. Tell me about a time when your mobile app had to handle going into the background or getting killed by the operating system while the user was in the middle of filling out a form or inputting data.
3. Can you tell me about a time when you got stuck on a bug or a technical task while working on a feature, and walk me through how you decided when and how to ask for help?
4. Can you share a time when you had to explain a technical issue or bug to someone outside of engineering, such as a product manager or support team member?
   Rating:
   Note:

### Y

1. Can you describe a time when you joined an existing codebase and had to figure out how a complex feature or module worked on your own?
2. Tell me about a time when you received constructive feedback on your code during a pull request review, and how you responded to it.
3. Can you tell me about a time you tracked down a tricky bug in a mobile app where the root cause wasn't obvious at first?
4. Can you share an example of a time when a small feature or bug fix took much longer than expected, and how you handled the situation with your team?
   Rating:
   Note:

## Setup complete-behavioral-junior+resume

> **Role:** mobile | **Level:** junior | **Type:** behavioral | **Questions:** 4
> **Job description:** none given (judge on role, level and the résumé)
> **Résumé:** Kotlin, Swift, Flutter, SQLite, Mobile Developer Intern, gym-log

Ranking: Y > X

### X

1. Can you tell me about a time during your mobile developer internship when you had to debug and fix a crash report under pressure?
2. When you worked on adding dark mode during your internship, how did you handle a disagreement with a team member or designer about how a UI component should look?
3. Can you walk me through how you collaborated with others to ship the offline sync feature in your workout tracker project?
4. When reviewing code written by someone else, how do you usually decide which feedback to prioritize before merging?
   Rating:
   Note:

### Y

1. Can you tell me about your part in a team project, whether from your internship or a bootcamp, and how you decided what to work on?
2. Thinking about a time you got stuck on a bug in your offline sync project, what did you try on your own before asking someone for help?
3. Can you tell me about a time you received code review feedback that stung or surprised you, and how you handled it?
4. Could you share an example of a time you had to explain a tricky technical issue or design choice to someone outside of engineering, and how you went about it?
   Rating:
   Note:

## Setup long-job-description-frontend-junior

> **Role:** frontend | **Level:** junior | **Type:** technical | **Questions:** 5
> **Job description:**
> About us: we are a small team building a booking platform for independent fitness studios. Thousands of studios use us to manage classes, memberships and payments, and their members book through our web app and our white-label mobile web pages. The role: you will join the customer-facing web team of six engineers and one designer. You will build and maintain booking flows, the member account area and the studio dashboard. Our stack is TypeScript, React, Next.js, React Query and Tailwind, with Playwright for end-to-end tests and Storybook for components. Accessibility matters to us: many members book on older phones, so performance on slow networks is part of every feature. What we expect: one to two years of professional experience with React and TypeScript, comfort writing tests, curiosity about how the API works behind the screens, and clear written communication, because we work across three time zones. Nice to have: experience with payment forms, internationalisation or design systems. We offer remote work, a learning budget and four weeks of holiday.

Ranking: Y > X

### X

1. When building a component like a modal or a custom dropdown in React, how do you ensure it is accessible to keyboard and screen reader users?
2. When you are building a React component that fetches data from an API, how do you handle loading, error, and empty states so the user understands what is happening?
3. How do you structure your tests in a Playwright end-to-end suite to ensure they remain reliable and do not become flaky as the application grows?
4. When reviewing a teammate's pull request that introduces a new React component, what specific aspects do you check before approving it?
5. When building a feature that needs to load data efficiently on a mobile web browser with a slow network connection, what strategies do you use to ensure the page remains responsive?
   Rating:
   Note:

### Y

1. When building a component like a member booking calendar in React, how do you decide which state should live inside the component versus higher up in the component tree or in a data-fetching library?
2. When you are writing tests for a Next.js application using React and TypeScript, how do you decide what to cover with unit tests versus end-to-end tests using Playwright?
3. When building a feature that fetches data from an API, how do you handle loading states, error states, and stale data in the UI?
4. When an image or a third-party script causes a performance drop on a slow mobile network, how do you investigate and improve the loading speed?
5. When you join a pull request review and notice that a teammate has introduced a significant amount of duplicated code across two React components, how do you approach discussing this feedback with them?
   Rating:
   Note:

## Setup long-job-description-frontend-junior+resume

> **Role:** frontend | **Level:** junior | **Type:** technical | **Questions:** 5
> **Job description:**
> About us: we are a small team building a booking platform for independent fitness studios. Thousands of studios use us to manage classes, memberships and payments, and their members book through our web app and our white-label mobile web pages. The role: you will join the customer-facing web team of six engineers and one designer. You will build and maintain booking flows, the member account area and the studio dashboard. Our stack is TypeScript, React, Next.js, React Query and Tailwind, with Playwright for end-to-end tests and Storybook for components. Accessibility matters to us: many members book on older phones, so performance on slow networks is part of every feature. What we expect: one to two years of professional experience with React and TypeScript, comfort writing tests, curiosity about how the API works behind the screens, and clear written communication, because we work across three time zones. Nice to have: experience with payment forms, internationalisation or design systems. We offer remote work, a learning budget and four weeks of holiday.
> **Résumé:** JavaScript, React, CSS, Jest, Figma, IndexedDB, Service Workers, Frontend Intern, study-buddy

Ranking: X > Y

### X

1. When building a web app that needs to work offline like the flashcard app you listed, how do you handle state synchronization and data caching between the client and the server?
2. When building a responsive layout for a settings page in an internal dashboard, how do you decide between CSS Grid and Flexbox for structuring the interface?
3. When reviewing a teammate's pull request that contains several accessibility issues, how do you decide which feedback to leave as blocking changes versus suggestions?
4. When an asynchronous operation like an API request hangs or fails silently in a React component, what steps do you take in your browser developer tools to find the cause?
5. When writing automated tests for a React component in a project like your flashcard app, how do you decide what behavior to test with unit tests versus end-to-end tests?
   Rating:
   Note:

### Y

1. When building user interfaces in React, how do you manage component state when multiple parts of your application need access to the same data?
2. How would you approach testing a React component that relies on asynchronous data fetching?
3. How would you optimize a React application that is experiencing performance issues due to frequent re-renders?
4. When building a feature that interacts with an API, how do you handle loading states and error handling in your UI components?
5. When writing automated tests for a web application using tools like Jest, how do you decide which parts of a user flow to test with unit tests versus end-to-end tests?
   Rating:
   Note:

## Setup near-empty-data-intern

> **Role:** data | **Level:** intern | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role and level only)

Ranking: Y > X

### X

1. When working with a dataset that contains missing values, duplicates, and incorrect data types, how do you decide whether to drop, fill, or flag those issues, and what impact do those choices have on your final results?
2. Can you walk through a specific time when you had to explain a complex technical bug or design choice to someone outside your field, such as a product manager or client, and how you ensured they understood the impact?
3. When you are collaborating on a team project and need to review a teammate's technical solution or code before merging it, what specific aspects do you look at, and how do you decide what feedback to give?
   Rating:
   Note:

### Y

1. When building a data pipeline, how do you decide whether to process data in batches or in real-time streams?
2. What steps would you take to clean and prepare a dataset that contains missing values and duplicate rows before loading it into a database?
3. Imagine a query running against a database table with millions of rows is taking too long to return results; how would you investigate and improve its performance?
   Rating:
   Note:

## Setup near-empty-data-intern+resume

> **Role:** data | **Level:** intern | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role, level and the résumé)
> **Résumé:** SQL, Python, pandas, dbt, DuckDB, bike-share-analysis

Ranking: Y > X

### X

1. When cleaning a dataset with missing values and duplicates, how do you decide whether to drop those rows, fill them, or flag them?
2. Thinking about the bike-share data project you listed, can you walk through a specific query where you used SQL joins and how you verified that the join didn't duplicate any rows?
3. Thinking about a time you presented a data finding to an audience, what chart did you choose, what caveats did you include, and how did you structure your explanation?
   Rating:
   Note:

### Y

1. When working with large datasets in Python like the ones in your bike-share analysis project, how do you decide whether to process the data in memory using pandas or push the computation down to a database?
2. When building transformation models with dbt, what approach do you use to structure your models and choose between views versus tables for intermediate steps?
3. How would you design a SQL query or transformation to handle and flag missing or duplicate records in a large dataset before running an aggregation?
   Rating:
   Note:

## Setup neither-backend-junior

> **Role:** backend | **Level:** junior | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role and level only)

Ranking: Y > X

### X

1. When you join a new project as a junior developer, how do you approach reading and understanding an existing codebase for the first time?
2. When reviewing a pull request on code you didn't write, what specific things do you look for before approving it?
3. If a feature you deployed works locally and in staging, but throws an error in production, what steps do you take to debug and resolve the issue?
   Rating:
   Note:

### Y

1. When designing a REST API, how do you decide whether to return a 400 Bad Request, a 401 Unauthorized, or a 404 Not Found response?
2. Before shipping a change to production on a project you work on, what specific cases do you test and how do you decide what to leave to manual checking?
3. How would you design a database schema with customers and orders, and how do you decide which columns need an index?
   Rating:
   Note:

## Setup neither-devops-mid

> **Role:** devops | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role and level only)

Ranking: X > Y

### X

1. When designing a CI/CD pipeline for a microservices architecture, what strategies do you use to manage deployments and rollbacks safely when multiple services depend on each other?
2. When managing infrastructure state in a team where multiple engineers apply changes, how do you handle state locking and prevent configuration drift?
3. When an application deployment causes a sudden spike in error rates in a production Kubernetes cluster, what is your diagnostic process for identifying whether the issue originates from the application code, the configuration, or the underlying infrastructure?
   Rating:
   Note:

### Y

1. How do you determine what metrics and alert thresholds to set for a new microservice to ensure you know it is unhealthy before users report it?
2. Walk through how you investigate a production problem where the cause is unclear across the application, network, and cloud infrastructure.
3. How do you review a teammate's pull request or infrastructure change when you know less about that specific domain than the author?
   Rating:
   Note:

## Setup neither-frontend-senior

> **Role:** frontend | **Level:** senior | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role and level only)

Ranking: Y > X

### X

1. When building a complex, data-heavy single-page application, how do you design a scalable state management architecture that avoids unnecessary re-renders across deeply nested component trees?
2. For a large-scale frontend application handling significant real-time updates, how do you approach designing an offline-first caching and synchronization strategy?
3. When mentoring a growing frontend team on a large codebase, how do you establish and enforce architectural standards and code quality metrics without slowing down feature delivery?
   Rating:
   Note:

### Y

1. A key customer-facing web application has seen its Core Web Vitals degrade over the past few quarters as features were added, resulting in poor Largest Contentful Paint and Interaction to Next Paint metrics. How would you systematically audit, diagnose, and remediate these performance bottlenecks at scale?
2. How would you approach designing a scalable frontend architecture and state management strategy for a large enterprise dashboard that frequently processes and renders thousands of live data points simultaneously without freezing the UI thread?
3. How would you design a comprehensive testing strategy for a complex frontend codebase shared across multiple autonomous product teams, balancing high test coverage and confidence against regression risks and build pipeline performance?
   Rating:
   Note:

## Setup notes-designer-mid

> **Role:** designer | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Product designer for a budgeting app used by first-time earners. You turn product goals into user flows and screens, run quick usability tests with real users, and check with engineers what can ship this quarter. You write the words in forms and error messages, and you track whether a redesign improved sign-up completion. Figma and a portfolio with research behind the decisions are required.

Ranking: Y > X

### X

1. How do you turn a vague product brief into user flows and wireframes for a new feature?
2. How do you collaborate with engineers to check the technical feasibility of a design before it is finalized?
3. Can you walk me through a specific piece of work you owned from an unclear request all the way to release, including any scope you had to cut and the risks you spotted early?
   Rating:
   Note:

### Y

1. Walk me through your process for turning a vague product goal—like increasing sign-up completion—into initial wireframes and user flows in Figma.
2. How do you collaborate with engineers early in the design phase to ensure your flows and screens can actually ship within the current quarter?
3. When you run quick usability tests on a prototype with real users, how do you decide which feedback to act on immediately versus what to ignore for later?
   Rating:
   Note:

## Setup notes-devops-senior

> **Role:** devops | **Level:** senior | **Type:** technical | **Questions:** 3
> **Job description:**
> Senior DevOps engineer for a payments platform on AWS. You own the CI/CD pipelines with safe rollback, manage infrastructure with Terraform, run our Kubernetes clusters and set up the alerts on-call relies on. You lead the response when production breaks for no obvious reason and keep backups and access controls audit-ready. 6+ years running production systems.

Ranking: Y > X

### X

1. Can you walk through how you designed a CI/CD pipeline from commit to production, specifically detailing the gates that stop a bad build and how your automated rollback mechanism works?
2. How do you manage your Terraform state and ensure safe peer reviews and planning before changes are applied to production?
3. When an incident occurs in production with no obvious root cause and multiple teams are involved, how do you scope and lead the investigation without jumping to conclusions?
   Rating:
   Note:

### Y

1. When architecting a high-throughput payments platform on AWS using Terraform, how do you manage state and blast radius across multiple environments while preventing configuration drift?
2. How would you design a zero-downtime CI/CD deployment pipeline for a critical service running on Kubernetes that ensures safe rollbacks if a failure occurs post-release?
3. When an unexplainable performance degradation or outage hits production, how do you lead the diagnostic response and structure your alerting strategy to minimize mean time to resolution?
   Rating:
   Note:

## Setup notes-fullstack-mid

> **Role:** fullstack | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Full-stack engineer for our clinic booking product. You will build features across a Next.js front end and a Python API: patients pick a slot, pay a deposit and get reminders. You agree request and response shapes with the mobile team, add login with roles for staff and patients, write tests for each feature and ship it behind a flag. 3+ years with React and a server-side language; PostgreSQL experience is a plus.

Ranking: X > Y

### X

1. When designing a database schema for a booking system in PostgreSQL where multiple patients might attempt to reserve the exact same clinic time slot simultaneously, how do you handle concurrency to prevent double-booking?
2. When building a Next.js front end that needs to stay synchronized with a Python API and support feature flags for shipping new clinic booking features, how do you structure your component and state management so that flags can be toggled without breaking the user experience?
3. When integrating a Python API with a mobile team where you need to agree on request and response shapes, how do you manage breaking changes to those API contracts over time?
   Rating:
   Note:

### Y

1. Can you walk through how you designed an API contract or schema between a client application and a backend service to keep them in sync, and how you handled changes when old client versions were still making requests?
2. Can you describe a full-stack feature you built across a front-end framework and a server-side language, explaining how you tested the complete flow from user action to database persistence and handled its release?
3. When designing database schemas for a feature like a booking system in PostgreSQL, how do you approach handling concurrent writes for the same time slot, and what trade-offs do you consider between locking strategies?
   Rating:
   Note:

## Setup notes-mobile-mid

> **Role:** mobile | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> React Native developer for a field-inspection app used on construction sites with patchy signal. Inspectors fill forms and take photos offline; the app syncs when they are back online. You will improve start-up time and battery use, roll out releases in stages and track crashes after each release. 3+ years building iOS and Android apps.

Ranking: Y > X

### X

1. When building an offline-first mobile app that needs to sync local form data and photos once connectivity returns, how do you typically design the local persistence and synchronization architecture?
2. How would you approach profiling and improving the startup time of a React Native application on both iOS and Android?
3. When you need to investigate a crash spike reported in production after releasing a new version of a mobile app, what steps do you take to identify the root cause using crash reporting and monitoring tools?
   Rating:
   Note:

### Y

1. How would you design a local storage and sync queue so that inspectors can fill out forms and attach photos while completely offline, and how does the app handle syncing those changes when network connectivity returns?
2. How would you approach profiling and fixing a React Native app that suffers from slow start-up times and high battery consumption on lower-end devices?
3. How do you manage staged rollouts and crash monitoring for mobile app releases when a critical bug is discovered after the update reaches production?
   Rating:
   Note:

## Setup notes-qa-junior

> **Role:** qa | **Level:** junior | **Type:** technical | **Questions:** 3
> **Job description:**
> Junior QA tester for a food-delivery web and mobile app. You will write test cases for new features, check orders through the API with Postman and confirm the data in the database with SQL, retest fixes on Android, iOS and the browser, and write bug reports developers can reproduce. 1 year of manual testing; Jira experience is a plus.

Ranking: Y > X

### X

1. When you are writing test cases for a new feature in a web application, how do you decide which positive and negative scenarios to include?
2. When checking order data in a database using SQL to confirm a transaction went through correctly, how do you verify the information across multiple related tables?
3. When you find a bug during manual testing on an Android device that developers cannot reproduce locally, what steps do you take to help them diagnose the issue?
   Rating:
   Note:

### Y

1. When testing a new order feature where you need to verify both the user interface and the database, how do you confirm that the data written to the database matches what was submitted through the app?
2. When you are retesting a bug fix for an order checkout flow that was reported on Android and the web browser, how do you decide which devices, operating systems, and screen sizes to cover before signing off?
3. Can you walk through the steps and details you include in a bug report for an intermittent payment failure so that a developer can successfully reproduce it?
   Rating:
   Note:

## Setup strong-backend-mid

> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:**
> Backend developer for a payments API in Python and PostgreSQL.

Ranking: Y > X

### X

1. When designing a payment API endpoint that depends on PostgreSQL, how would you handle idempotency so that retried requests from a client do not result in double charging?
2. Can you walk me through the specific trade-offs between those two options regarding database storage and concurrent requests?
3. How would you manage data consistency across a charge operation and an order creation in PostgreSQL when both writes must succeed together?
4. Can you describe a production incident you handled involving a performance degradation or outage, and walk through how you identified the root cause using metrics, logs, or traces?
5. When caching is introduced to scale read performance for a high-traffic endpoint, what specific challenges around data invalidation and cache stampedes do you watch out for?
   Rating:
   Note:

### Y

1. When designing a RESTful API endpoint in Python for processing payments, how do you handle idempotency to prevent duplicate charges if a client retries a failed request?
2. When working with PostgreSQL for high-throughput payment transactions, what strategies do you use to prevent deadlocks when multiple concurrent requests attempt to update the same user account balances?
3. How would you design a rate-limiting mechanism for a public-facing API to protect your backend services from abuse while minimizing latency impact?
4. When scaling a backend service that relies on external payment gateways, how do you handle downstream timeouts or partial failures to maintain system resilience?
5. When migrating a large PostgreSQL database table containing millions of payment transaction records without taking the service offline, what approach would you use to apply schema changes safely?
   Rating:
   Note:

## Setup strong-backend-mid+resume

> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:**
> Backend developer for a payments API in Python and PostgreSQL.
> **Résumé:** Python, PostgreSQL, Redis, Celery, Docker, Backend Engineer, ledger-sync

Ranking: Y > X

### X

1. When designing a payment API endpoint that external clients depend on, how do you handle versioning and contract changes over time without breaking existing integrations?
2. When two separate writes, such as updating a ledger and recording a transaction, must both succeed to maintain data consistency, how do you handle partial failures and retries across the system?
3. When you need to handle asynchronous task processing with Celery alongside your PostgreSQL database, how do you prevent duplicate execution if a task is retried after a network timeout?
4. When adding a Redis cache in front of PostgreSQL to speed up read-heavy payment queries, how do you manage cache invalidation and prevent a cache stampede when the key expires?
5. When handling an urgent production incident involving slow database queries during peak traffic, what specific metrics and logs do you check first to identify the bottleneck before applying a mitigation?
   Rating:
   Note:

### Y

1. When designing a payment processing service in Python, how would you handle database transaction isolation levels to prevent double-spending or race conditions on account balances?
2. How would you design a Celery task queue in Python to handle retries for failed payment attempts without processing the same charge twice?
3. In the nightly reconciliation project you listed, how did you handle large volumes of payment records in PostgreSQL to ensure the process completed within its time window without locking production tables?
4. When using Redis alongside PostgreSQL for caching or rate limiting in a backend service, how do you handle data consistency between the two stores if a failure occurs halfway through an update?
5. How would you structure a Docker multi-stage build for a Python backend service to keep the final image size small and secure for production deployment?
   Rating:
   Note:

## Setup strong-backend-mid-no-jd+resume

> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:** none given (judge on role, level and the résumé)
> **Résumé:** Python, PostgreSQL, Redis, Celery, Docker, Backend Engineer, ledger-sync

Ranking: Y > X

### X

1. When you design a new API endpoint that other internal teams will depend on, how do you handle versioning and breaking changes without disrupting existing clients?
2. When two separate database writes must both succeed together, such as recording a payment and updating an order status, how do you ensure consistency, and what challenges arise if a retry or external message queue gets involved?
3. When you introduce a caching layer to scale read performance for a high-traffic endpoint, how do you handle invalidation and prevent a cache stampede during peak load?
4. Thinking about a production incident you handled on a project you listed, how did you first notice the issue and which telemetry data helped you isolate the root cause before applying a fix?
5. When reviewing a technical design or pull request from a teammate in an area where you have less domain knowledge than the author, how do you approach your review to ensure correctness and manage risk effectively?
   Rating:
   Note:

### Y

1. When designing a Celery task queue for processing asynchronous jobs, how do you handle task failures and ensure that transient errors don't lead to permanent data loss?
2. When using PostgreSQL alongside a task queue like Celery, what strategies do you use to prevent race conditions or duplicate processing when multiple workers pick up the same job simultaneously?
3. When building a background job system that interacts with relational databases, how do you manage database connection pooling effectively so that high worker concurrency doesn't exhaust the available connections?
4. When integrating Redis into an existing Python backend for caching or rate limiting, what specific failure modes do you plan for if the Redis instance becomes unavailable or unresponsive?
5. When containerizing a Python backend application that relies on multiple external services, how do you design your Docker setup and orchestration to handle startup ordering and health dependencies gracefully?
   Rating:
   Note:
