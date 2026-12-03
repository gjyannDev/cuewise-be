# Blind ranking
For each setup, rank the 3 question sets from best to worst on the Ranking line, e.g. `Ranking: Z > Y > X`.
Judge each set against the setup's role, level and job description (the quoted lines under its heading).
Optional, under each set: `Rating:` four whole numbers from 1 to 5, in this order: fit (role and level), relevance (job description; `-` when there is none), variety, specificity, e.g. `Rating: 4 5 3 4`; and `Note:` one line on why you ranked it so.

## Setup complete-behavioral-junior
> **Role:** mobile | **Level:** junior | **Type:** behavioral | **Questions:** 4
> **Job description:** none given (judge on role and level only)

Ranking: Z > Y > X

### X
1. Can you tell me about a time when you got stuck on a bug and had to ask for help?
2. Tell me about a time when an app you worked on had to handle being sent to the background or killed by the system while the user was entering data.
3. Describe a time when you had to ensure a screen layout worked across different screen sizes and with large text turned on.
4. Can you tell me about a time when you had to explain a complex bug or technical issue to someone outside of your engineering team, like a product manager or support staff?
Rating:
Note:

### Y
1. Can you tell me about a time when you got stuck on a bug and had to ask a teammate or senior developer for help?
2. Tell me about a time when an app you worked on behaved unexpectedly or lost user data when it went into the background or was killed by the system.
3. Can you share an example of how you made a mobile screen work properly across different screen sizes, such as a small phone and a tablet, or when large text accessibility settings were enabled?
4. Can you describe a time when you had to explain a technical issue or bug to someone outside of engineering, such as a product manager or a support team?
Rating:
Note:

### Z
1. Can you tell me about a time you had to fix a bug in a mobile app when you weren't entirely sure what was causing it?
2. Tell me about a time you received critical feedback on a pull request for a mobile app feature. How did you handle that feedback, and what did you change in your code?
3. Can you describe a time when you had to learn a new mobile development tool or framework quickly to deliver a small feature?
4. Tell me about a time you had a disagreement with another developer or designer about how a mobile UI component should behave. How did you resolve it?
Rating:
Note:

## Setup near-empty-data-intern
> **Role:** data | **Level:** intern | **Type:** technical | **Questions:** 3
> **Job description:** none given (judge on role and level only)

Ranking: Y > Z > X

### X
1. When you are working with a real dataset for a data development task, how do you typically handle missing values, duplicates, and incorrect data types before using the data?
2. How would you review a teammate's code or technical solution before it gets merged into a shared project?
3. How would you explain a complex data pipeline issue or technical change to someone outside of your technical team, such as a product manager?
Rating:
Note:

### Y
1. When building a data pipeline, how would you decide whether to process incoming data in real-time versus in scheduled batches?
2. Imagine you are writing a Python script to process a large CSV file that is too big to fit into your computer's memory all at once. How would you design your code to read and process the file efficiently?
3. When designing a simple database table to store user activity logs, how would you decide which columns need indexes to speed up future queries?
Rating:
Note:

### Z
1. When you are working with a dataset that contains missing values, duplicates, and incorrect data types, how do you decide whether to drop, fill, or flag those issues, and how do your choices impact the final dataset?
2. Imagine you are reviewing a teammate's pull request on a data pipeline and notice a complex piece of logic with no comments or documentation. How would you approach your review, and what specific aspects would you focus on before approving it?
3. How would you explain a complex data pipeline error and its business impact to a non-technical product manager who needs to decide whether to delay a feature release?
Rating:
Note:

## Setup notes-designer-mid
> **Role:** designer | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Product designer for a budgeting app used by first-time earners. You turn product goals into user flows and screens, run quick usability tests with real users, and check with engineers what can ship this quarter. You write the words in forms and error messages, and you track whether a redesign improved sign-up completion. Figma and a portfolio with research behind the decisions are required.

Ranking: Z > Y > X

### X
1. When you are given an unclear product goal for a new feature, what steps do you take to translate it into user flows and wireframes before starting on visual design?
2. Can you describe a specific time user research directly changed a design decision you made, including how you chose the method and who you spoke to?
3. How do you determine whether a redesigned user flow has been successful after release, and what metrics do you track to evaluate its performance?
Rating:
Note:

### Y
1. How do you turn a vague product brief into user flows and wireframes, and what specific questions do you ask before you start drawing screens?
2. Can you walk me through a specific feature you designed from an unclear request to release, highlighting a major risk you spotted early and how you handled it?
3. Can you give a concrete example of how a poorly worded question or instruction in a form affected user success, and how you tested and fixed it?
Rating:
Note:

### Z
1. Walk me through your process for turning a vague product goal—like increasing sign-up completion—into initial wireframes and user flows in Figma.
2. Can you describe a specific time when you had to scale back your design because engineers said it could not ship this quarter, and how you decided what to cut?
3. How do you plan and conduct a quick usability test with real users for a new screen, and what metrics or signals do you look for to decide if it works?
Rating:
Note:

## Setup notes-devops-senior
> **Role:** devops | **Level:** senior | **Type:** technical | **Questions:** 3
> **Job description:**
> Senior DevOps engineer for a payments platform on AWS. You own the CI/CD pipelines with safe rollback, manage infrastructure with Terraform, run our Kubernetes clusters and set up the alerts on-call relies on. You lead the response when production breaks for no obvious reason and keep backups and access controls audit-ready. 6+ years running production systems.

Ranking: Y > X > Z

### X
1. Can you walk through how you manage infrastructure changes using Terraform across multiple environments while preventing drift and handling state management securely?
2. How do you design a CI/CD pipeline deployment strategy for zero-downtime releases on Kubernetes with automated rollback if error rates spike?
3. When an unidentifiable production outage occurs across both the application layer and underlying AWS infrastructure, how do you systematically isolate the root cause and ensure safe mitigation?
Rating:
Note:

### Y
1. Can you walk me through a CI/CD pipeline you built from commit to production, including how you handled promotion between environments and automated rollbacks when something went wrong?
2. How do you manage your Terraform infrastructure code and state files across multiple environments while ensuring safe planning and peer review before changes are applied?
3. When an incident occurs in production for no obvious reason and multiple services are affected, how do you lead the investigation, narrow down the root cause, and structure your on-call alerting and runbooks to prevent future recurrence?
Rating:
Note:

### Z
1. When an unexpected infrastructure change applied via Terraform breaks a critical production service, what strategy do you use to quickly restore stability while preventing further drift between your state and actual cluster state?
2. How would you design a zero-downtime rolling update strategy for a stateful workload running in Kubernetes that relies on persistent volumes, specifically addressing how you prevent data corruption during the transition?
3. When designing alerts for an on-call rotation to minimize alert fatigue while catching genuine outages, how do you determine your SLOs and threshold metrics?
Rating:
Note:

## Setup notes-fullstack-mid
> **Role:** fullstack | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> Full-stack engineer for our clinic booking product. You will build features across a Next.js front end and a Python API: patients pick a slot, pay a deposit and get reminders. You agree request and response shapes with the mobile team, add login with roles for staff and patients, write tests for each feature and ship it behind a flag. 3+ years with React and a server-side language; PostgreSQL experience is a plus.

Ranking: Z > Y > X

### X
1. Can you walk me through how you designed and implemented a feature that required coordinating changes across both a front-end framework and a backend API?
2. How do you ensure that client and server applications stay in sync when you need to make a breaking change to an API contract that older client versions are still calling?
3. When building a new user-facing feature that interacts with a PostgreSQL database, how do you approach schema design and query optimization for data that needs to handle high read volumes and concurrent bookings?
Rating:
Note:

### Y
1. Can you walk me through how you designed and implemented a full-stack feature from the database up to the frontend, specifically how you tested the complete user journey and rolled it out safely to production?
2. When designing an API consumed by multiple clients like web and mobile, how do you handle versioning and breaking changes without disrupting existing users?
3. When multiple clients and server instances depend on a shared database, how would you approach rolling out a schema migration that requires a breaking change to a table structure?
Rating:
Note:

### Z
1. When designing a database schema in PostgreSQL for a booking system where multiple patients might attempt to reserve the exact same clinic slot simultaneously, how do you prevent double bookings and ensure data integrity?
2. When building the Next.js front end for this clinic booking flow, how do you handle state management and error recovery when a user's payment deposit fails or times out after they have already selected a time slot?
3. When integrating your Python API with an external payment gateway for deposits, how do you handle webhook delivery failures or retries to ensure your database remains consistent with the payment provider's state?
Rating:
Note:

## Setup notes-mobile-mid
> **Role:** mobile | **Level:** mid | **Type:** technical | **Questions:** 3
> **Job description:**
> React Native developer for a field-inspection app used on construction sites with patchy signal. Inspectors fill forms and take photos offline; the app syncs when they are back online. You will improve start-up time and battery use, roll out releases in stages and track crashes after each release. 3+ years building iOS and Android apps.

Ranking: Y > X > Z

### X
1. How would you design the local data storage and synchronization queue for a mobile app that needs to function reliably offline and sync changes when connectivity returns?
2. Can you walk me through a specific situation where you profiled and fixed a performance issue related to start-up time or battery drain on a mobile device?
3. How do you manage staged rollouts and crash reporting for a mobile release, and what steps do you take when a crash spike is detected after a version goes live?
Rating:
Note:

### Y
1. When building a mobile application that needs to handle patchy network signals and offline data entry, how do you typically architect the local storage and synchronization layer to ensure data integrity and avoid conflicts?
2. How would you approach optimizing the start-up time of a React Native app that has a large bundle size and several third-party native modules initializing at launch?
3. When you roll out a new mobile release in stages and notice a sudden spike in production crashes after the update, how do you investigate the issue and decide whether to halt the rollout or hotfix?
Rating:
Note:

### Z
1. How would you design an offline-first architecture for a form-based app that needs to sync its data reliably when connectivity is restored?
2. How would you manage staged rollouts and crash reporting for a mobile app to ensure stability after a new release goes live?
3. What is your approach to structuring a comprehensive testing strategy for a mobile app to catch critical bugs before they reach production?
Rating:
Note:

## Setup notes-qa-junior
> **Role:** qa | **Level:** junior | **Type:** technical | **Questions:** 3
> **Job description:**
> Junior QA tester for a food-delivery web and mobile app. You will write test cases for new features, check orders through the API with Postman and confirm the data in the database with SQL, retest fixes on Android, iOS and the browser, and write bug reports developers can reproduce. 1 year of manual testing; Jira experience is a plus.

Ranking: Z > Y > X

### X
1. When you are writing test cases for a new feature in a web application, how do you decide which positive and negative scenarios to include?
2. When checking order data in the database with SQL after an API test, how do you verify that the correct records were created?
3. When you find a bug in the mobile app that developers are unable to reproduce, what steps do you take to gather more information and update your bug report?
Rating:
Note:

### Y
1. When testing a new checkout feature for a food-delivery app, how do you design your test cases to cover both the happy path and potential edge cases?
2. When you verify a successful order placement on the checkout screen, how do you check the data behind the scenes using tools like Postman and SQL to confirm everything was saved correctly?
3. When you find a bug during your testing, what specific details do you include in your bug report to ensure a developer can reproduce and fix it quickly?
Rating:
Note:

### Z
1. When you find a bug in the food-delivery app that needs to be fixed, what information and steps do you include in the bug report so that a developer can successfully reproduce it?
2. Suppose a registration form has an age field that only accepts values from 18 to 60 inclusive; which specific inputs would you choose to test this field, and why?
3. When an order total displayed on the checkout screen does not match the amount saved in the database, how would you investigate where the discrepancy is coming from using an API client and SQL?
Rating:
Note:

## Setup strong-backend-mid
> **Role:** backend | **Level:** mid | **Type:** technical | **Questions:** 5
> **Job description:**
> Backend developer for a payments API in Python and PostgreSQL.

Ranking: X > Y > Z

### X
1. When designing a database schema for a high-volume payment processing system in PostgreSQL, what strategies do you use to ensure data integrity while handling concurrent transactions?
2. When building a RESTful API in Python, how do you handle idempotency for critical write operations like processing a payment, and what challenges might you face during retries?
3. How would you design a rate-limiting mechanism for a public-facing API to protect your backend services from being overwhelmed by a single tenant?
4. When an external payment gateway your API depends on starts experiencing intermittent timeouts or latency spikes, how do you handle those failures on the backend to maintain system resilience?
5. When migrating a PostgreSQL database schema for a high-traffic table with millions of rows without causing downtime or locking issues, what is your approach?
Rating:
Note:

### Y
1. When designing a REST API endpoint that other client teams depend on, how do you handle client retries safely for non-safe operations like creating a payment, and how do you structure versioning to avoid breaking existing integrations?
2. When you have a workflow where a payment charge and an order record must both be successfully written to PostgreSQL, how do you handle partial failures or retries to ensure data consistency across both tables?
3. When you introduce a caching layer to read-heavy parts of a payments service to reduce database load, how do you handle invalidation and prevent a cache stampede during peak traffic?
4. Can you walk through how you would investigate and debug a production payments API endpoint that behaves correctly in staging but experiences intermittent high latency and timeouts under real user load?
5. When you need to explain a complex backend architectural change or a tricky performance bug to non-technical stakeholders, such as product managers or customer support teams, how do you structure your explanation so they understand the impact and what is needed from them?
Rating:
Note:

### Z
1. An API endpoint in a Python web service is fast in testing but slow under production load with concurrent requests to PostgreSQL. How would you investigate and find the root cause?
2. When designing a caching layer for a PostgreSQL-backed payments API, what strategies do you use to handle cache invalidation and prevent cache stampedes under high concurrency?
3. Can you share a specific production incident you handled involving either database performance or caching, and walk through how you noticed it, mitigated it, and what you changed afterward?
4. When developing a new feature for the payments API, what is your approach to structuring and selecting test cases before shipping to production?
5. Can you describe a situation where you took ownership of a significant feature or release from initial requirements to production, including a risk you identified early and how you managed it?
Rating:
Note:
