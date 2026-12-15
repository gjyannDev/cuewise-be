# Blind ranking
For each setup, rank the 3 question sets from best to worst on the Ranking line, e.g. `Ranking: Z > Y > X`.
Judge each set against the setup's role, level and job description (the quoted lines under its heading).
Optional, under each set: `Rating:` four whole numbers from 1 to 5, in this order: fit (role and level), relevance (job description; `-` when there is none), variety, specificity, e.g. `Rating: 4 5 3 4`; and `Note:` one line on why you ranked it so.

## Setup complete-behavioral-junior
> **Role:** mobile | **Level:** junior | **Type:** behavioral | **Questions:** 4
> **Job description:** none given (judge on role and level only)

Ranking:

### X
1. Suppose the app is suddenly sent to the background by the operating system while the user is typing out a long form, and when they reopen it, their unsaved input is gone. How would you handle saving and restoring that state so the user doesn't lose their work?
2. Tell me about a time you ran into a bug or layout issue across different phone screen sizes and how you figured out what was causing it.
3. When building a mobile screen that needs to work across both small phones and large tablets, would you rather rely mostly on percentage-based flexible layouts or fixed-size building blocks with explicit constraints, and why do you take that side?
4. Imagine a support team tells you a critical feature is completely broken for users on a flaky mobile network, and they are getting frustrated complaints. How would you explain this issue and what you are doing about it to the non-technical support team?
Rating:
Note:

### Y
1. Imagine a user is typing a long message in your app, receives a phone call that pushes the app to the background, and when they return, the screen has reloaded and their text is gone. How would you handle this scenario to prevent data loss?
2. Tell me about a time on a mobile project when you faced a difficult bug or unexpected crash during everyday development, and how you went about figuring out what was causing it.
3. When building a new mobile screen, would you rather rely entirely on platform-native UI components or use a cross-platform layout framework, and why do you prefer that approach?
4. Imagine your mobile app loses its internet connection while a user is in the middle of a workflow, and the screen just freezes without any indication of what happened. How would you redesign this interaction so the user understands the network state and knows what to do next?
Rating:
Note:

### Z
1. Imagine you are reviewing a pull request for a junior teammate's new feature on a mobile app, and you notice a potential performance bottleneck that wasn't there before. How would you bring this up in your feedback, and what steps would you take to help them resolve it?
2. Tell me about a time when you had to debug an issue in a mobile app where the root cause wasn't obvious. What was the challenge, and how did you track it down?
3. When working on a mobile app, do you think it is better to prioritize writing automated tests for every new feature or to ship the feature faster and add tests later, and why?
4. Imagine you are about to merge a bug fix right before a scheduled app release, but you notice it introduces a minor layout quirk on smaller phone screens. What would you do in that situation, and how would you decide whether to ship it or hold the release?
Rating:
Note:

## Setup long-job-description-frontend-junior
> **Role:** frontend | **Level:** junior | **Type:** technical | **Questions:** 5
> **Job description:**
> About us: we are a small team building a booking platform for independent fitness studios. Thousands of studios use us to manage classes, memberships and payments, and their members book through our web app and our white-label mobile web pages. The role: you will join the customer-facing web team of six engineers and one designer. You will build and maintain booking flows, the member account area and the studio dashboard. Our stack is TypeScript, React, Next.js, React Query and Tailwind, with Playwright for end-to-end tests and Storybook for components. Accessibility matters to us: many members book on older phones, so performance on slow networks is part of every feature. What we expect: one to two years of professional experience with React and TypeScript, comfort writing tests, curiosity about how the API works behind the screens, and clear written communication, because we work across three time zones. Nice to have: experience with payment forms, internationalisation or design systems. We offer remote work, a learning budget and four weeks of holiday.

Ranking:

### X
1. How would you design a reusable button component in React and TypeScript that supports loading and disabled states while meeting accessibility standards?
2. How does React manage component re-renders when state updates, and what causes unnecessary renders in a large component tree?
3. How does React Query manage caching and background refetching of server data, and what problem does that solve compared to storing fetched data in local component state?
4. How would you design a client-side form validation and submission flow for a booking checkout page using TypeScript and React?
5. How would you design a client-side search and filtering component for a studio class list that handles rapid typing by users on slow networks?
Rating:
Note:

### Y
1. How would you design a reusable button component in React that supports a loading spinner and different visual variants while remaining accessible to screen readers?
2. How does React Query handle caching and background refetching, and what problem does this solve compared to fetching data inside a useEffect hook?
3. How do controlled and uncontrolled components differ in React, and when would you choose one over the other for a form input?
4. How would you structure a Next.js page that fetches and displays a list of fitness classes, keeping the initial load fast while allowing users to filter by studio location?
5. How would you design a Playwright end-to-end test for a multi-step booking flow where a user selects a class, fills in guest details, and completes a payment?
Rating:
Note:

### Z
1. How would you design a reusable modal component in React so that it traps keyboard focus and handles screen-reader announcements correctly?
2. How does React Query manage server state caching and background refetching, and what problem does it solve compared to keeping that data in component state?
3. How does Next.js handle client-side navigation versus server-side rendering, and when would you choose one over the other for a page in our booking app?
4. How would you design a Playwright end-to-end test for a critical user flow like booking a class, and how would you handle flaky tests caused by network latency?
5. How would you design a responsive data table component for our studio dashboard that remains usable and readable on both desktop screens and narrow mobile viewports?
Rating:
Note:

## Setup near-empty-data-intern
> **Role:** data | **Level:** intern | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role and level only)

Ranking:

### X
1. How would you design a simple data cleaning pipeline to handle missing values and duplicates in a raw customer dataset before loading it into an analysis table?
2. What is the difference between filling missing values with a default like zero versus imputing them with the median, and when would you choose one over the other?
3. How would you design a data processing pipeline that reads a large CSV file line by line to compute the total revenue per product category without running out of memory?
Rating:
Note:

### Y
1. How would you design a simple data pipeline to ingest daily CSV sales files, handle missing values, and store the cleaned records in a database?
2. How does an inner join differ from a left outer join when combining two datasets, and what happens to the rows from the left dataset that have no match?
3. How would you design a database schema for an online bookstore that tracks books, authors, and customer orders, and what indexes would you add to make searching by book title efficient?
Rating:
Note:

### Z
1. How would you design a simple data pipeline to ingest daily CSV files from a partner API and load them into a database for reporting?
2. How does indexing a database table improve query performance, and what is the cost of having too many indexes?
3. How would you design a simple process to detect and handle missing or corrupted records in an incoming dataset before loading it into a data warehouse?
Rating:
Note:

## Setup notes-designer-mid
> **Role:** designer | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Product designer for a budgeting app used by first-time earners. You turn product goals into user flows and screens, run quick usability tests with real users, and check with engineers what can ship this quarter. You write the words in forms and error messages, and you track whether a redesign improved sign-up completion. Figma and a portfolio with research behind the decisions are required.

Ranking:

### X
1. How would you design the onboarding flow for a budgeting app so first-time earners understand the core value before creating an account?
2. How do you decide when you have enough qualitative user research data to make a design decision, and what do you do when stakeholders demand more data?
3. How do you measure whether a budgeting flow update is successful after launch, and which key metrics do you look at beyond sign-up completion?
Rating:
Note:

### Y
1. How would you design the onboarding flow for a budgeting app targeting first-time earners to balance gathering necessary financial details without overwhelming the user?
2. How do you determine when a design is simple enough for users to complete quickly versus when additional friction is necessary to collect accurate financial data?
3. What does usability testing cost a product team in time and momentum, and when is that investment worth it before shipping a new feature?
Rating:
Note:

### Z
1. How would you design a budgeting onboarding flow for first-time earners to complete in under two minutes?
2. How do you decide when to remove a friction point in a user flow versus keeping it to ensure data quality?
3. What does usability testing cost a product team in terms of time and momentum, and when is it worth that investment?
Rating:
Note:

## Setup notes-devops-senior
> **Role:** devops | **Level:** senior | **Type:** technical | **Questions:** 3
> **Job description:**
> Senior DevOps engineer for a payments platform on AWS. You own the CI/CD pipelines with safe rollback, manage infrastructure with Terraform, run our Kubernetes clusters and set up the alerts on-call relies on. You lead the response when production breaks for no obvious reason and keep backups and access controls audit-ready. 6+ years running production systems.

Ranking:

### X
1. How would you design a CI/CD pipeline on AWS with automated rollback mechanisms for a payments platform, and what criteria would trigger a rollback?
2. How does Terraform state locking work in a team environment, and what happens when two engineers try to apply overlapping changes simultaneously?
3. What is the operational cost of running Kubernetes control plane upgrades in production, and how do you manage the risk of API deprecations across major versions?
Rating:
Note:

### Y
1. How would you design a CI/CD pipeline for a microservices architecture on AWS that enables automated zero-downtime deployments and safe rollbacks?
2. How do you manage remote state and ensure safe review workflows when multiple engineers collaborate on the same Terraform codebase across different environments?
3. How do you decide what metrics and symptoms to alert on for a distributed system, and how do you prevent alert fatigue for the on-call team?
Rating:
Note:

### Z
1. How would you design a zero-downtime deployment pipeline in Kubernetes using Terraform for underlying AWS infrastructure and a safe rollback mechanism for failed releases?
2. What does a canary deployment strategy cost you in terms of complexity and overhead, and when is that trade-off actually worth making for a production payments platform?
3. How does an immutable infrastructure approach work with Terraform and container images, and what challenges does it introduce for stateful workloads like a payments ledger?
Rating:
Note:

## Setup notes-fullstack-mid
> **Role:** fullstack | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Full-stack engineer for our clinic booking product. You will build features across a Next.js front end and a Python API: patients pick a slot, pay a deposit and get reminders. You agree request and response shapes with the mobile team, add login with roles for staff and patients, write tests for each feature and ship it behind a flag. 3+ years with React and a server-side language; PostgreSQL experience is a plus.

Ranking:

### X
1. How would you design the API contract between our Next.js frontend and Python backend for the clinic booking flow to ensure we can introduce breaking changes later without breaking older mobile clients?
2. How do database isolation levels work in PostgreSQL, and what specific problem does read committed solve compared to repeatable read when handling concurrent clinic slot bookings?
3. How would you design a database migration strategy in PostgreSQL to add a new required column to a high-traffic bookings table without causing downtime or blocking concurrent writes?
Rating:
Note:

### Y
1. How would you design an API endpoint in Python to handle patient slot reservations securely against double-booking under high concurrency?
2. How does transaction isolation level and database-level locking protect against race conditions in PostgreSQL when two patients book the same slot simultaneously?
3. How would you design a Next.js front-end flow with feature flags to let staff view and toggle new booking features without affecting patient users?
Rating:
Note:

### Z
1. How would you design an API endpoint for booking a clinic slot that handles double-booking attempts when two patients pick the exact same time simultaneously?
2. How does optimistic concurrency control work in a database, what problem does it solve, and when would you choose it over pessimistic locking?
3. How would you design a feature flag system to safely roll out a breaking change to a Python API used by both web and mobile clients?
Rating:
Note:

## Setup notes-mobile-mid
> **Role:** mobile | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> React Native developer for a field-inspection app used on construction sites with patchy signal. Inspectors fill forms and take photos offline; the app syncs when they are back online. You will improve start-up time and battery use, roll out releases in stages and track crashes after each release. 3+ years building iOS and Android apps.

Ranking:

### X
1. How would you design an offline-first data sync mechanism in React Native that handles conflict resolution when two inspectors edit the same record while offline?
2. How does the React Native bridge or JSI work when communicating between JavaScript and native modules, and what performance implications should you consider when passing large base64-encoded inspection photos across it?
3. How does the mobile operating system's memory management handle background tasks and process termination for React Native apps, and how would you ensure an ongoing photo upload isn't abruptly killed by the OS?
Rating:
Note:

### Y
1. How would you design a local sync queue for a React Native app that must store form submissions and photos offline and upload them reliably when connectivity returns?
2. How does the React Native JavaScript bridge impact performance when passing large data payloads or frequent updates between native modules and the JavaScript thread?
3. How do staged rollouts and feature flags work together to manage risk when releasing a critical update for a mobile application?
Rating:
Note:

### Z
1. How would you design a local persistence and sync queue for a React Native app that lets inspectors fill forms and take photos offline?
2. How does React Native's bridge or JSI handle passing large amounts of image data between the native side and the JavaScript thread, and what are the performance trade-offs of each approach?
3. How do staged rollouts differ between the Apple App Store and Google Play, and how do you handle a critical crash discovered in a version that has already been deployed to a subset of users?
Rating:
Note:

## Setup notes-qa-junior
> **Role:** qa | **Level:** junior | **Type:** technical | **Questions:** 3
> **Job description:**
> Junior QA tester for a food-delivery web and mobile app. You will write test cases for new features, check orders through the API with Postman and confirm the data in the database with SQL, retest fixes on Android, iOS and the browser, and write bug reports developers can reproduce. 1 year of manual testing; Jira experience is a plus.

Ranking:

### X
1. When testing a web application, what is the difference between a functional test and a non-functional test?
2. How would you design a test case for a new checkout feature on our food-delivery app, and what steps would you include to make sure a developer can reproduce any issues?
3. How does API testing with a tool like Postman differ from UI testing in a browser, and what kind of bugs is each best at catching?
Rating:
Note:

### Y
1. How do you verify that an API response and the data displayed on a user's screen match, and what steps do you take when they do not?
2. How would you design a test case for a new checkout feature in a food-delivery app, including both the UI steps and the SQL query to verify the order was saved correctly?
3. How does boundary value analysis work when testing an ordering feature, and when is it most useful?
Rating:
Note:

### Z
1. How do boundary value analysis and equivalence partitioning work when you are choosing test inputs for a numeric field?
2. How would you design a set of manual test cases for a new checkout flow in a food-delivery app, and which core scenarios would you prioritize for your first pass?
3. How do you verify that an order placed in the mobile app correctly updates both the backend API response and the underlying database?
Rating:
Note:

## Setup strong-backend-mid
> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:**
> Backend developer for a payments API in Python and PostgreSQL.

Ranking:

### X
1. How do database transaction isolation levels prevent concurrency anomalies, and what trade-offs do you consider when choosing between Read Committed and Repeatable Read in a high-throughput system?
2. How would you design the database schema and transaction flow for a checkout endpoint that needs to simultaneously record a payment charge and update the corresponding order status without risking partial updates?
3. How would you design a caching layer for a high-traffic payment status endpoint using Redis, and how would you handle cache invalidation when a payment state changes to prevent serving stale data to clients?
4. How do distributed tracing and structured logging complement each other when debugging a slow downstream API call in a production environment?
5. How would you design a breaking change for a public payments API endpoint used by external clients, including your approach to versioning, deprecation windows, and ensuring backwards compatibility?
Rating:
Note:

### Y
1. How do database isolation levels prevent concurrency anomalies like race conditions in a high-throughput payments system?
2. How would you design a rate-limiting middleware in Python for an API endpoint to prevent abuse without rejecting legitimate payment requests?
3. How would you design a database migration strategy in PostgreSQL to safely deploy a breaking schema change to a high-volume transactions table without causing downtime?
4. How does connection pooling work in a Python backend application communicating with PostgreSQL, and what are the failure modes when the pool is exhausted under heavy load?
5. How would you design an asynchronous worker architecture in Python to process failed payment webhook deliveries with exponential backoff and retry limits?
Rating:
Note:

### Z
1. How do you decide when to introduce a read-through cache for a PostgreSQL-backed API endpoint, and what specific failure modes do you watch out for once it is in place?
2. How would you design a caching layer for a high-traffic Python payments API to handle invalidation when underlying records change frequently in PostgreSQL?
3. How would you design the database migration strategy in PostgreSQL for a zero-downtime deployment of a breaking schema change in a payments API?
4. How do you determine what test coverage is necessary before shipping a high-risk change to a payments API, and how do you handle edge cases like boundary values and failure states?
5. How would you design an observability and alerting pipeline for a payments API to detect silent failures, such as transactions that time out between the app and the database?
Rating:
Note:
