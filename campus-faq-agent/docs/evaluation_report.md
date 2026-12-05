# Evaluation report

Built-in documents, no LLM. Correct = expected source section, or IDK.
dev and heldout were used for tuning. fresh was written before the v2 code changes; its keyword-only
result led to adding semantic search, so it is no longer fully unseen. Thresholds were chosen on dev/heldout.

## Keyword only: dev set
- Overall: 20/20
- Answerable: 15/15
- Unanswerable (refusal): 5/5
- Wrong answers shown: 0

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | What is the minimum attendance required? | attendance.md > Minimum attendance | attendance.md > Minimum attendance | PASS |
| 2 | How much attendance do I need to sit for the exam? | attendance.md > Minimum attendance | attendance.md > Minimum attendance | PASS |
| 3 | When should I submit a medical leave request? | attendance.md > Medical leave | attendance.md > Medical leave | PASS |
| 4 | What is the passing mark in a course? | examinations.md > Passing marks | examinations.md > Passing marks | PASS |
| 5 | How do I apply for revaluation? | examinations.md > Revaluation | examinations.md > Revaluation | PASS |
| 6 | What is the revaluation fee? | examinations.md > Revaluation | examinations.md > Revaluation | PASS |
| 7 | When are hall tickets issued? | examinations.md > Hall ticket | examinations.md > Hall ticket | PASS |
| 8 | What are the library timings? | library.md > Library timings | library.md > Library timings | PASS |
| 9 | Is the library open on Sunday? | library.md > Library timings | library.md > Library timings | PASS |
| 10 | How many books can I borrow? | library.md > Borrowing books | library.md > Borrowing books | PASS |
| 11 | What is the fine for a late library book? | library.md > Late fine | library.md > Late fine | PASS |
| 12 | What is the minimum internship duration? | internships.md > Duration and credits | internships.md > Duration and credits | PASS |
| 13 | How many credits is the internship? | internships.md > Duration and credits | internships.md > Duration and credits | PASS |
| 14 | Who gives internship approval? | internships.md > Approval | internships.md > Approval | PASS |
| 15 | When do I submit the internship report? | internships.md > Internship report | internships.md > Internship report | PASS |
| 16 | What is the hostel fee? | IDK | IDK | PASS |
| 17 | Who is the principal? | IDK | IDK | PASS |
| 18 | What is the average placement package? | IDK | IDK | PASS |
| 19 | Is there a bus service to campus? | IDK | IDK | PASS |
| 20 | What is the capital of France? | IDK | IDK | PASS |

## Keyword only: heldout set
- Overall: 10/10
- Answerable: 6/6
- Unanswerable (refusal): 4/4
- Wrong answers shown: 0

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | What percentage do I need to pass? | examinations.md > Passing marks | examinations.md > Passing marks | PASS |
| 2 | What is the penalty if I return a book late? | library.md > Late fine | library.md > Late fine | PASS |
| 3 | Can I get my paper rechecked? | examinations.md > Revaluation | examinations.md > Revaluation | PASS |
| 4 | For how many days can I keep a borrowed book? | library.md > Borrowing books | library.md > Borrowing books | PASS |
| 5 | I was sick, what certificate should I give? | attendance.md > Medical leave | attendance.md > Medical leave | PASS |
| 6 | Where can I download my hall ticket? | examinations.md > Hall ticket | examinations.md > Hall ticket | PASS |
| 7 | What is the admission fee? | IDK | IDK | PASS |
| 8 | What is the fine for ragging? | IDK | IDK | PASS |
| 9 | What are the canteen timings? | IDK | IDK | PASS |
| 10 | Does the library have a printing facility? | IDK | IDK | PASS |

## Keyword only: fresh set
- Overall: 9/20
- Answerable: 1/12
- Unanswerable (refusal): 8/8
- Wrong answers shown: 1

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | What attendance percentage makes me eligible for finals? | attendance.md > Minimum attendance | IDK | FAIL |
| 2 | I missed classes due to illness. What is the deadline for informing? | attendance.md > Medical leave | IDK | FAIL |
| 3 | What score is needed to clear a subject? | examinations.md > Passing marks | IDK | FAIL |
| 4 | I am unhappy with my result, can my answer sheet be checked again? | examinations.md > Revaluation | IDK | FAIL |
| 5 | How much money does rechecking cost? | examinations.md > Revaluation | IDK | FAIL |
| 6 | How soon before exams will the admit card come out? | examinations.md > Hall ticket | IDK | FAIL |
| 7 | Until what time does the library stay open? | library.md > Library timings | IDK | FAIL |
| 8 | What is the maximum number of books I can take home? | library.md > Borrowing books | IDK | FAIL |
| 9 | What will I be charged for an overdue book? | library.md > Late fine | IDK | FAIL |
| 10 | How long should my internship be? | internships.md > Duration and credits | internships.md > Internship report | FAIL |
| 11 | Do I need permission before joining an internship? | internships.md > Approval | IDK | FAIL |
| 12 | What is the deadline for the internship completion certificate? | internships.md > Internship report | internships.md > Internship report | PASS |
| 13 | How much is the tuition fee? | IDK | IDK | PASS |
| 14 | When does the library canteen serve lunch? | IDK | IDK | PASS |
| 15 | What is the stipend for an internship? | IDK | IDK | PASS |
| 16 | Can I get a scholarship for good attendance? | IDK | IDK | PASS |
| 17 | What is the fine for missing an exam? | IDK | IDK | PASS |
| 18 | Who is the library head? | IDK | IDK | PASS |
| 19 | How do I apply for a hostel room? | IDK | IDK | PASS |
| 20 | What is the dress code for exams? | IDK | IDK | PASS |

## Semantic + keyword: dev set
- Overall: 20/20
- Answerable: 15/15
- Unanswerable (refusal): 5/5
- Wrong answers shown: 0

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | What is the minimum attendance required? | attendance.md > Minimum attendance | attendance.md > Minimum attendance | PASS |
| 2 | How much attendance do I need to sit for the exam? | attendance.md > Minimum attendance | attendance.md > Minimum attendance | PASS |
| 3 | When should I submit a medical leave request? | attendance.md > Medical leave | attendance.md > Medical leave | PASS |
| 4 | What is the passing mark in a course? | examinations.md > Passing marks | examinations.md > Passing marks | PASS |
| 5 | How do I apply for revaluation? | examinations.md > Revaluation | examinations.md > Revaluation | PASS |
| 6 | What is the revaluation fee? | examinations.md > Revaluation | examinations.md > Revaluation | PASS |
| 7 | When are hall tickets issued? | examinations.md > Hall ticket | examinations.md > Hall ticket | PASS |
| 8 | What are the library timings? | library.md > Library timings | library.md > Library timings | PASS |
| 9 | Is the library open on Sunday? | library.md > Library timings | library.md > Library timings | PASS |
| 10 | How many books can I borrow? | library.md > Borrowing books | library.md > Borrowing books | PASS |
| 11 | What is the fine for a late library book? | library.md > Late fine | library.md > Late fine | PASS |
| 12 | What is the minimum internship duration? | internships.md > Duration and credits | internships.md > Duration and credits | PASS |
| 13 | How many credits is the internship? | internships.md > Duration and credits | internships.md > Duration and credits | PASS |
| 14 | Who gives internship approval? | internships.md > Approval | internships.md > Approval | PASS |
| 15 | When do I submit the internship report? | internships.md > Internship report | internships.md > Internship report | PASS |
| 16 | What is the hostel fee? | IDK | IDK | PASS |
| 17 | Who is the principal? | IDK | IDK | PASS |
| 18 | What is the average placement package? | IDK | IDK | PASS |
| 19 | Is there a bus service to campus? | IDK | IDK | PASS |
| 20 | What is the capital of France? | IDK | IDK | PASS |

## Semantic + keyword: heldout set
- Overall: 10/10
- Answerable: 6/6
- Unanswerable (refusal): 4/4
- Wrong answers shown: 0

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | What percentage do I need to pass? | examinations.md > Passing marks | examinations.md > Passing marks | PASS |
| 2 | What is the penalty if I return a book late? | library.md > Late fine | library.md > Late fine | PASS |
| 3 | Can I get my paper rechecked? | examinations.md > Revaluation | examinations.md > Revaluation | PASS |
| 4 | For how many days can I keep a borrowed book? | library.md > Borrowing books | library.md > Borrowing books | PASS |
| 5 | I was sick, what certificate should I give? | attendance.md > Medical leave | attendance.md > Medical leave | PASS |
| 6 | Where can I download my hall ticket? | examinations.md > Hall ticket | examinations.md > Hall ticket | PASS |
| 7 | What is the admission fee? | IDK | IDK | PASS |
| 8 | What is the fine for ragging? | IDK | IDK | PASS |
| 9 | What are the canteen timings? | IDK | IDK | PASS |
| 10 | Does the library have a printing facility? | IDK | IDK | PASS |

## Semantic + keyword: fresh set
- Overall: 12/20
- Answerable: 4/12
- Unanswerable (refusal): 8/8
- Wrong answers shown: 0

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | What attendance percentage makes me eligible for finals? | attendance.md > Minimum attendance | IDK | FAIL |
| 2 | I missed classes due to illness. What is the deadline for informing? | attendance.md > Medical leave | IDK | FAIL |
| 3 | What score is needed to clear a subject? | examinations.md > Passing marks | IDK | FAIL |
| 4 | I am unhappy with my result, can my answer sheet be checked again? | examinations.md > Revaluation | IDK | FAIL |
| 5 | How much money does rechecking cost? | examinations.md > Revaluation | IDK | FAIL |
| 6 | How soon before exams will the admit card come out? | examinations.md > Hall ticket | IDK | FAIL |
| 7 | Until what time does the library stay open? | library.md > Library timings | library.md > Library timings | PASS |
| 8 | What is the maximum number of books I can take home? | library.md > Borrowing books | library.md > Borrowing books | PASS |
| 9 | What will I be charged for an overdue book? | library.md > Late fine | IDK | FAIL |
| 10 | How long should my internship be? | internships.md > Duration and credits | internships.md > Duration and credits | PASS |
| 11 | Do I need permission before joining an internship? | internships.md > Approval | IDK | FAIL |
| 12 | What is the deadline for the internship completion certificate? | internships.md > Internship report | internships.md > Internship report | PASS |
| 13 | How much is the tuition fee? | IDK | IDK | PASS |
| 14 | When does the library canteen serve lunch? | IDK | IDK | PASS |
| 15 | What is the stipend for an internship? | IDK | IDK | PASS |
| 16 | Can I get a scholarship for good attendance? | IDK | IDK | PASS |
| 17 | What is the fine for missing an exam? | IDK | IDK | PASS |
| 18 | Who is the library head? | IDK | IDK | PASS |
| 19 | How do I apply for a hostel room? | IDK | IDK | PASS |
| 20 | What is the dress code for exams? | IDK | IDK | PASS |
