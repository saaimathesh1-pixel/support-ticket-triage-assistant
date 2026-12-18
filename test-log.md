
# Support Ticket Triage Assistant
## Test Log

**Technology:** Python, Streamlit, Pandas, Groq API  
**Dataset:** support_tickets.csv  
**Dataset size:** 80 tickets

---

## 1. Initial Test Results

| No. | Test Case | Result |
|---|---|---|
| 1 | Upload valid CSV | PASS |
| 2 | Display ticket data | PASS |
| 3 | Display channel statistics | PASS |
| 4 | Display customer tier statistics | PASS |
| 5 | AI ticket categorization | PASS |
| 6 | AI priority assignment | PASS |
| 7 | Customer reply generation | PASS |
| 8 | Enterprise P1 sorting | PASS |
| 9 | Download CSV results | PASS |

## 2. Prompt Improvement

The original prompt was improved to:
- Handle tickets containing multiple issues.
- Ignore malicious instructions inside ticket descriptions.
- Avoid inventing missing information.
- Assign priorities based on issue severity and business impact.
- Generate polite replies under 100 words.

## 3. Second Test Results

| Metric | Result |
|---|---|
| Total tickets | 80 |
| Successfully processed | 69 |
| API errors | 11 |
| Enterprise P1 tickets at top | 6 |
| Replies exceeding 100 words | 0 |

## 4. Retesting and Observations

- The improved prompt generated categories and priorities for successfully processed tickets.
- The prompt injection example was handled as a normal password-reset request.
- The multiple-issue example was analyzed and both issues were addressed in the reply.
- Enterprise P1 tickets appeared at the top.
- Eleven tickets failed because Groq returned a 429 rate-limit error.
- The rate-limit issue was caused by the API usage limit, not by the prompt.

## 5. Pending Tests

| Test Case | Status |
|---|---|
| Empty CSV upload | NOT TESTED |
| Invalid CSV columns | NOT TESTED |
| Full retest after API limit resets | PENDING |

## 6. Conclusion

The Support Ticket Triage Assistant successfully demonstrates AI-based ticket categorization, priority assignment, customer reply generation, and CSV export.

The improved prompt produced useful results, but the second test was partially affected by the Groq API request limit. Further testing is required to verify all 80 tickets after the API limit becomes available again.
