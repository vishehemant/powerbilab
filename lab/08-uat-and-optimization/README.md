# Module 08 — UAT, Optimization & Adoption

## Objective

Conduct structured user acceptance testing, optimize Power BI dashboards for production, and prepare the organization for adoption.

---

## 8.1 User Acceptance Testing (UAT)

### UAT Process

```
1. Define test scenarios with business users
2. Prepare UAT environment (Power BI Service workspace)
3. Conduct guided testing sessions
4. Collect feedback (structured forms)
5. Prioritize and implement changes
6. Re-test and obtain sign-off
```

### Exercise 8.1.1 — Create a UAT Test Plan

**UAT Test Plan Template:**

| Test ID | Scenario | Steps | Expected Result | Tester | Status | Notes |
|---------|----------|-------|----------------|--------|--------|-------|
| UAT-001 | Verify monthly revenue | Open Dashboard → Select Year 2024 → Check Jan revenue | Matches MSTR: $1,234,567 | Business User A | | |
| UAT-002 | Drill from Category to Product | Click Electronics bar → verify products shown | Same products as MSTR drilldown | Business User B | | |
| UAT-003 | Region filter | Select East from slicer → verify all visuals update | All visuals show East only | Business User A | | |
| UAT-004 | Export to Excel | Click Export on sales table | Excel file matches visual data | Business User C | | |
| UAT-005 | Date range prompt | Select Jan 1 - Mar 31 → verify results | Matches MSTR prompt with same dates | Business User B | | |
| UAT-006 | Mobile view | Open on tablet/phone | Dashboard is readable and functional | Business User D | | |
| UAT-007 | Scheduled email | Verify subscription email received | PDF/image of dashboard received on schedule | Business User A | | |

### Exercise 8.1.2 — Conduct a UAT Session

**Session Agenda (90 minutes):**

| Time | Activity |
|------|----------|
| 0-10 min | Introduction: explain what changed and what hasn't |
| 10-20 min | Demo: walk through the new Power BI report |
| 20-60 min | Hands-on: users execute test cases |
| 60-75 min | Discussion: collect verbal feedback |
| 75-90 min | Wrap-up: prioritize issues, agree on next steps |

**Feedback Collection Form:**

```
UAT Feedback Form

Tester Name: ____________________
Date: ____________________
Report Tested: ____________________

Overall Rating (1-5): ____

Data Accuracy:
  [ ] All numbers match my expectations
  [ ] Some numbers seem off (describe below)
  [ ] Significant discrepancies found

Usability:
  [ ] Easy to navigate
  [ ] Somewhat confusing
  [ ] Difficult to use

What works well?
_________________________________________________

What needs improvement?
_________________________________________________

Missing features from the old system?
_________________________________________________

Priority Issues (must fix before go-live):
_________________________________________________

Signature: _____________ Date: _____________
```

### Exercise 8.1.3 — Incorporate Feedback

Create a feedback tracking sheet:

| Feedback ID | Description | Source | Priority | Action | Status |
|-------------|------------|--------|----------|--------|--------|
| FB-001 | "Month sort is wrong" | User A | High | Sort Month Name by Month Number | Fixed |
| FB-002 | "Need to see last year comparison" | User B | Medium | Add LY measure to matrix | In Progress |
| FB-003 | "Colors don't match brand" | User C | Low | Update theme JSON | Pending |

---

## 8.2 Performance Optimization

### 8.2.1 Model Size Optimization

| Technique | How | Impact |
|-----------|-----|--------|
| Remove unused columns | Delete columns not used in any measure, relationship, or visual | High |
| Reduce cardinality | Round timestamps to date; bin continuous values | High |
| Use integer keys | Replace text keys with integer surrogate keys | Medium |
| Disable auto date/time | Options → Data Load → uncheck "Auto date/time" | Medium |
| Avoid calculated columns | Move calculations to Power Query | Medium |

**Exercise:** In Power BI Desktop, go to **File → Options → Data Load** and uncheck "Auto date/time for new files."

### 8.2.2 DAX Query Optimization

| Pattern | Slow | Fast |
|---------|------|------|
| Avoid FILTER on large tables | `CALCULATE(SUM(Sales[revenue]), FILTER(Sales, Sales[amount] > 100))` | `CALCULATE(SUM(Sales[revenue]), Sales[amount] > 100)` |
| Use variables | `[A] / [B] + [A] * 0.1` (evaluates [A] twice) | `VAR a = [A] RETURN a / [B] + a * 0.1` |
| Avoid iterators when possible | `SUMX(Sales, Sales[qty] * Sales[price])` (if column exists) | `SUM(Sales[revenue])` (if column exists) |
| Use DISTINCTCOUNT over COUNTROWS + VALUES | `COUNTROWS(VALUES(Sales[customer_key]))` | `DISTINCTCOUNT(Sales[customer_key])` |
| Avoid EARLIER | `EARLIER()` in calculated columns | Use variables or `RANKX` |

### 8.2.3 Visual-Level Optimization

| Technique | Description |
|-----------|-------------|
| Limit visuals per page | Keep 6-8 visuals max per page |
| Avoid high-cardinality visuals | Don't put 100K rows in a table visual; use Top N filter |
| Use bookmarks for toggle views | Instead of showing everything, let users toggle between views |
| Disable visual interactions | If visuals don't need to cross-filter, disable interactions |
| Use aggregations | For large DirectQuery models, define pre-aggregated tables |

### Exercise 8.2.4 — Performance Analyzer

1. In Power BI Desktop: **View → Performance Analyzer → Start recording**
2. Interact with the report (click slicers, change pages)
3. Review results:
   - DAX Query time
   - Visual Display time
   - Other time
4. Click "Copy query" for slow visuals and paste into DAX Studio for optimization

---

## 8.3 Power BI Service Deployment

### Exercise 8.3.1 — Publish to Power BI Service

1. In Power BI Desktop: **Home → Publish**
2. Select the target workspace
3. After publishing, go to [app.powerbi.com](https://app.powerbi.com)
4. Configure:
   - **Dataset settings** → Data source credentials
   - **Scheduled refresh** → Set refresh schedule
   - **Gateway connection** → Select the configured gateway

### Exercise 8.3.2 — Configure Gateway and Scheduled Refresh

1. Install and configure **On-premises Data Gateway** (see Module 02)
2. In Power BI Service:
   - Workspace → Dataset → Settings → Gateway connection
   - Map the data source to the gateway
   - Set credentials
3. Schedule refresh:
   - Frequency: Daily
   - Time: 6:00 AM (before business hours)
   - Failure notification: Email to admin
   - Time zone: Set appropriately

### Exercise 8.3.3 — Create a Power BI App

1. Workspace → Create app
2. Configure:
   - Name: "Sales Analytics (Migrated from MSTR)"
   - Navigation: Select pages to include, set the order
   - Audience: Specific security groups
3. Publish the app
4. Share the app link with users

### Exercise 8.3.4 — Set Up Subscriptions (Replacing MSTR Subscriptions)

For each MicroStrategy subscription, create a Power BI equivalent:

| MSTR Subscription | Power BI Equivalent |
|-------------------|-------------------|
| Email with PDF attachment | Power BI email subscription (with snapshot) |
| Scheduled cache refresh | Scheduled dataset refresh |
| Alert on metric threshold | Data-driven alert on card/KPI visual |
| Distribution to file share | Power Automate flow to export and save |

**Steps:**
1. Open the report in Power BI Service
2. Click **Subscribe to emails** (top menu)
3. Configure: frequency, recipients, subject, included pages
4. For alerts: Pin a card visual to a dashboard → Set alert → configure threshold

---

## 8.4 Change Management & Adoption

### Exercise 8.4.1 — Create a Migration Communication Plan

| Phase | Audience | Message | Channel |
|-------|----------|---------|---------|
| Announcement | All users | "We are migrating from MicroStrategy to Power BI" | Email + Town Hall |
| Training | Report consumers | "How to use the new Power BI reports" | Workshop + Video |
| Preview | Power users | "Early access to new dashboards — provide feedback" | Dedicated workspace |
| Go-Live | All users | "New reports are live — here's how to access them" | Email + Slack/Teams |
| Decommission | All users | "MicroStrategy will be retired on [date]" | Email + Calendar block |
| Support | All users | "Where to get help with Power BI" | Help desk + FAQ |

### Exercise 8.4.2 — Build a Quick-Reference Guide for Users

Create a one-page PDF or wiki page:

```
Power BI Quick Reference — For Former MicroStrategy Users

ACCESS:
  - URL: app.powerbi.com
  - App: "Sales Analytics" (find in Apps section)
  - Mobile: Download "Power BI" app from App Store / Play Store

NAVIGATION:
  - Pages = panels/tabs (use page tabs at bottom)
  - Slicers = prompts (select values to filter)
  - Click a bar/chart = cross-filter other visuals (like MSTR selectors)
  - Right-click → Drill down = drill to next hierarchy level

EXPORT:
  - Click "..." on any visual → Export data
  - File → Export to PDF (full report)
  - Subscribe → Get email snapshots

HELP:
  - Support: [helpdesk@company.com]
  - Training videos: [internal wiki link]
  - FAQs: [internal wiki link]
```

### Exercise 8.4.3 — Parallel Run Plan

Run both systems simultaneously for a transition period:

| Week | MicroStrategy | Power BI | Action |
|------|--------------|----------|--------|
| 1-2 | Primary | Preview (read-only) | Users compare outputs, report issues |
| 3-4 | Available | Primary | Users switch; MSTR available as fallback |
| 5-6 | Read-only | Primary | MSTR accessible but no longer updated |
| 7+ | Decommissioned | Primary | MSTR access removed |

---

## 8.5 Post-Migration Monitoring

Set up monitoring after go-live:

| Metric | Tool | Target |
|--------|------|--------|
| Report usage | Power BI Usage Metrics | Track adoption rate vs MSTR baseline |
| Refresh failures | Power BI admin email alerts | Zero failures |
| Query performance | Premium Metrics app | Avg query < 3s |
| User satisfaction | Survey (2 weeks post-launch) | > 4/5 rating |
| Support tickets | Help desk tracking | Declining week over week |

---

## Deliverables Checklist

- [ ] UAT test plan created with comprehensive test cases
- [ ] UAT sessions conducted and feedback collected
- [ ] Feedback items triaged, prioritized, and resolved
- [ ] Performance optimization applied (model size, DAX, visuals)
- [ ] Reports published to Power BI Service
- [ ] Gateway configured and scheduled refresh working
- [ ] Power BI app created and shared with users
- [ ] Subscriptions configured to replace MSTR subscriptions
- [ ] Change management communications sent
- [ ] Quick-reference guide created for users
- [ ] Parallel run plan in place
- [ ] Post-migration monitoring configured

---

## Congratulations!

You have completed the full MicroStrategy to Power BI migration lab. You now have hands-on experience with:

1. Documenting MicroStrategy architecture and metadata
2. Setting up the complete toolchain
3. Mapping schema objects between platforms
4. Migrating reports and dashboards
5. Converting metrics and business logic to DAX
6. Building Power BI data models with proper relationships and security
7. Validating data accuracy and functional parity
8. Conducting UAT and optimizing for production
9. Deploying to Power BI Service and managing adoption

**Return to** → [Main Lab Guide](../LAB-GUIDE.md)
