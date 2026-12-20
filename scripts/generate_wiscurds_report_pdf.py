"""Generate the WISCURDS Program Final Report PDF.

A single closing report for the WISCURDS program: what the program set out to
deliver, how each phase built toward it, and what was delivered at the end.
Uses the same F2F Academy palette and layout as the LASER review
(generate_laser_review_pdf.py) so the two read as one family of documents.

Content is drawn from the WISCURDS pages on the F2F Academy site:
taskList/wiscurds-key-milestones.md and the per-phase task guides.

Run:
    DYLD_FALLBACK_LIBRARY_PATH=/opt/homebrew/lib python3 scripts/generate_wiscurds_report_pdf.py
(The DYLD variable lets WeasyPrint find Homebrew's pango libraries on macOS.)
"""

import os
from weasyprint import HTML, CSS

OUTPUT_PATH = os.path.join(
    os.path.dirname(__file__), "..", "F2F_WISCURDS_Program_Report.pdf"
)

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>WISCURDS Program 2026: Final Report</title>
</head>
<body>

  <!-- Title block -->
  <div class="title-block">
    <h1 class="brand">F2F Academy</h1>
    <p class="subtitle">FINAL PROGRAM REPORT: WISCURDS 2026</p>
  </div>

  <table class="info-table">
    <tbody>
      <tr><td class="info-label">PROGRAM</td><td class="info-value">WISCURDS: Farm2Facts student development program, 2026 cohort</td></tr>
      <tr><td class="info-label">PLATFORM</td><td class="info-value">Farm2Facts (F2F): Vue 3 frontend, Rails 6.1 + MySQL backend with a Grape API</td></tr>
      <tr><td class="info-label">STUDENTS</td><td class="info-value">Aditya, Yahia (Project A: Admin Dashboard); Dhruv, Soham (Project B: Wisconet API)</td></tr>
      <tr><td class="info-label">PROGRAM STAFF</td><td class="info-value">Alfonso Morales (administrative), Garrett Smith (professional lead), Abanish Khatry (development lead and reviewer)</td></tr>
      <tr><td class="info-label">PERIOD</td><td class="info-value">Summer and Fall 2026. Milestones published July 2026; final phase guides published November 2026.</td></tr>
      <tr><td class="info-label">MATERIALS</td><td class="info-value">F2F Academy site: Project Milestones, Tasks by Phase, Development Structure Overview, per-phase task guides</td></tr>
      <tr><td class="info-label">STATUS</td><td class="info-value">Program complete. All six phases (0 to 5) carried through and the planned deliverables handed over.</td></tr>
    </tbody>
  </table>

  <!-- 1. Purpose -->
  <h2 class="h1">1.&nbsp;&nbsp;Purpose of This Report</h2>
  <p>
    This is the closing record for the WISCURDS 2026 program. It sets out what the program
    intended to deliver when it started, then follows the work phase by phase to show how each
    step built on the one before it, and ends by comparing what was delivered against the
    outcomes, deliverables, and success criteria the program defined at the outset.
  </p>
  <p>
    It is written for anyone who needs the whole picture in one read: the Kaufman Lab
    directors, the Market and Research team, the next program lead, or a developer picking up
    the Admin Dashboard or the Wisconet integration later.
  </p>

  <!-- 2. Background -->
  <h2 class="h1">2.&nbsp;&nbsp;Background</h2>
  <p>
    Farm2Facts is a UW-Madison initiative that supports farmers markets by collecting vendor,
    attendance, and sales data and modeling food access across communities. Market
    organizations, farmers markets, and individual vendors and producers submit data through
    the platform using instruments such as vendor applications, vendor sales slips, and visitor
    surveys. That data flows upward: vendors and producers report to their market, and markets
    report to their market organization.
  </p>
  <p>
    The platform is split across two repositories hosted on UW-Madison's GitLab: a Vue 3
    frontend (<code>farm2facts-frontend</code>) and a Rails 6.1 backend with a MySQL database
    and a Grape API (<code>farmers-coalition</code>). Both have been built over several years
    by people who are no longer on the project, so a large part of the program was about
    understanding what was already there before changing it.
  </p>
  <p>
    WISCURDS brought four student developers onto this codebase. Unlike an onboarding-only
    program, its aim was to leave behind working features in the live application: a cleaner
    database with an Admin Dashboard built on top of it, and external environmental data from
    the Wisconet station network surfaced inside each market's profile.
  </p>

  <!-- 3. What we set out to do -->
  <h2 class="h1">3.&nbsp;&nbsp;What We Set Out to Do</h2>
  <p>
    The program was planned up front as six phases, published on the F2F Academy Project
    Milestones page before work began. From Phase 2 onward the four students split into two
    teams of two, each owning one project through to the end.
  </p>

  <table>
    <thead>
      <tr><th style="width:12%">Phase</th><th style="width:30%">Name</th><th>Planned focus</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>0</strong></td><td>Project Onboarding and Team Setup</td><td>Repository access, local setup of both repos, and how the team communicates.</td></tr>
      <tr><td><strong>1</strong></td><td>Understanding F2F and Its Repositories' Current State</td><td>Study both repos and how they fit together, before changing anything.</td></tr>
      <tr><td><strong>2</strong></td><td>Data Source Investigation</td><td>Teams split to investigate the local database (Project A) and the Wisconet API (Project B).</td></tr>
      <tr><td><strong>3</strong></td><td>Data Cleaning and Feature Integration</td><td>Clean and extend the database; integrate Wisconet data into the Market Profile.</td></tr>
      <tr><td><strong>4</strong></td><td>Data Analytics and Usability Testing</td><td>Propose and build data processing and visualizations, then evaluate with users and test every development.</td></tr>
      <tr><td><strong>5</strong></td><td>Documentation and Handoff</td><td>Document the work and hand it off for the next cohort or team.</td></tr>
    </tbody>
  </table>

  <h3 class="h2">3a.&nbsp;&nbsp;Anticipated Outcomes</h3>
  <ul>
    <li>A <strong>cleaner, more reliable database</strong> backing the Admin Dashboard, with a data model that better reflects the real state of the markets.</li>
    <li>The <strong>Wisconet API integrated into the Market Profile</strong>, giving markets access to relevant external data alongside their own.</li>
    <li><strong>Meaningful analytics and visualizations</strong> in both the Admin Dashboard and the Market Profile, shaped by what the Market and Research team and end users actually need.</li>
  </ul>

  <h3 class="h2">3b.&nbsp;&nbsp;Success Criteria</h3>
  <p>The program would count as successful if:</p>
  <ol>
    <li>Both teams complete their build work and it is merged through the standard issue-branch-PR workflow.</li>
    <li>The database cleaning and schema work improves data quality without breaking existing functionality.</li>
    <li>The Wisconet integration and the analytics features work reliably and are validated through Phase 4 testing.</li>
    <li>The work is clearly documented so a future developer can understand and extend it.</li>
    <li>Students show growth in technical skills, collaboration, and working within a real development team.</li>
  </ol>

  <!-- 4. How the program was run -->
  <h2 class="h1">4.&nbsp;&nbsp;How the Program Was Run</h2>
  <p>
    Each phase had a milestone card describing what it covered and a task guide describing what
    to do, in order, as a stack of numbered cards with a clear "done when" line on each. A few
    working principles held across every phase and shaped the results as much as any single task.
  </p>
  <ul>
    <li><strong>Understand before changing.</strong> Phases 1 and 2 changed no application code or data. Every build decision in Phases 3 and 4 traces back to a finding the students recorded themselves, with evidence.</li>
    <li><strong>One delivery process from day one.</strong> Even the Phase 1 reports were committed on feature branches cut from <code>dev</code> and submitted as merge requests. By the time students touched real code, the branch, commit, and review cycle was routine.</li>
    <li><strong>Every change ships as code.</strong> No edits were made through the database GUI. Data changes were written as Rails migrations, so they are reviewable, repeatable, and recorded in history.</li>
    <li><strong>Archive before delete.</strong> Nothing was removed from a live table until a verified copy existed in an archive table, and every step was reconciled with recorded row counts.</li>
    <li><strong>LLM-assisted, human-verified.</strong> Students were encouraged to use Claude Code or another coding agent throughout, on the condition that every claim and every generated query was checked against the actual code, documentation, or database. Database credentials were never pasted into a prompt.</li>
    <li><strong>Weekly check-ins.</strong> The team met virtually every Wednesday through the summer, and on a schedule agreed together once the Fall semester began. Slack carried day-to-day work; email carried anything needing a record.</li>
  </ul>

  <!-- 5. Phase by phase -->
  <h2 class="h1">5.&nbsp;&nbsp;The Work, Phase by Phase</h2>

  <h3 class="h2">Phase 0: Project Onboarding and Team Setup</h3>
  <p>
    <strong>Goal.</strong> Every student can open both repositories, run both on their own machine,
    and reach the right person when stuck. No development work started until all three were true.
  </p>
  <p>
    <strong>What happened.</strong> Each student created a GitLab account with their @wisc.edu
    address and was granted access to both private repositories. They then stood up the Rails
    backend, its MySQL database, and the Vue frontend locally, following the existing Frontend and
    Backend setup guides and the Student Onboarding Plan, and confirmed the two ran together.
    Because local setup on a fresh machine is the least predictable part of the program, students
    kept a note of every problem they hit and how they got past it. Those notes fed back into the
    onboarding materials. Communication channels, points of contact, and the weekly check-in
    schedule were set in this phase.
  </p>
  <p><strong>Delivered.</strong> All four students onboarded, with repository access, both apps running locally, and a Phase 0 completion message including their setup notes.</p>

  <h3 class="h2">Phase 1: Understanding F2F and Its Repositories' Current State</h3>
  <p>
    <strong>Goal.</strong> Each student can explain how Farm2Facts works today, in their own words:
    what lives in each repository, how the frontend and backend talk, and where a single piece of
    data comes from and goes.
  </p>
  <p>
    <strong>What happened.</strong> Working individually, each student mapped the frontend (the
    top level of <code>src/</code>, the main views, and where data enters the app) and the backend
    (the Rails layout, the data model, and the Grape API), called the API themselves, and traced
    one feature end to end from the screen to the database and back. They kept a running list of
    open questions, which was treated as a graded part of the work rather than a weakness.
  </p>
  <p>
    <strong>Delivered.</strong> A <strong>Current State Understanding Report</strong> from each
    student, written as two files (one per repository) in a <code>wiscurds/</code> directory and
    submitted as merge requests into <code>dev</code> in both repos. This was each student's first
    complete pass through the branch, commit, merge request, and review cycle.
  </p>

  <h3 class="h2">Phase 2: Data Source Investigation</h3>
  <p>
    <strong>Goal.</strong> Understand what data we have, where it comes from, and what condition
    it is in, before anyone proposes changes. The four students split into two teams.
  </p>

  <p><strong>Project A: Admin Dashboard (Aditya and Yahia).</strong>
    The team analyzed the platform's own database through phpMyAdmin, read-only. They built a
    full table inventory, mapped how the tables relate, and mapped how the platform's three
    identities (individual producer, individual market, market organization) are stored and
    connect upward, tracing a real organization to market to producer chain. They then measured
    the data itself: volume, freshness, activity, completeness, duplicates, orphaned rows, and
    format consistency, recording a number and its source query for every finding.
  </p>
  <p>Their findings set the agenda for the rest of the project. Among them:</p>
  <ul>
    <li>38 relationships between tables, of which 24 link columns had no index and 7 Rails associations named columns that do not exist.</li>
    <li>Large groups of orphaned rows in <code>profiles</code>, <code>sales_slips</code>, and <code>visitor_counts</code> pointing at parents that no longer exist.</li>
    <li>Accounts in <code>users</code> that were entirely empty or carried no valid account type.</li>
    <li>Columns too sparse to build on honestly, for example <code>sales_slips.vendor_id</code> empty in 95.5% of rows, and a legacy <code>markets</code> table that no code still writes to.</li>
    <li>Date problems that would distort any time-based chart, such as 1,060 sales slips dated before 2010 and a visitor count dated 2109.</li>
  </ul>
  <p>
    The team also added a placeholder Admin Dashboard page to the frontend, giving Phase 4 a
    place to build into.
  </p>

  <p><strong>Project B: Wisconet API (Dhruv and Soham).</strong>
    Building on the LASER program's API exploration, the team surveyed the Wisconet API (its
    endpoints, versioning, authentication, measures, time ranges, and limits) and then answered
    the phase's central question in two halves: what the API needs from us to return data
    relevant to a given market, and whether our database already holds it. They tested candidate
    inputs directly, checked which location columns we hold and how complete and clean they are
    for each identity type, and sorted every required input into "we have it", "we can derive
    it", or "we do not have it", ending with one recommended path.
  </p>
  <p>
    The key finding was that Wisconet answers only for stations named by station id and offers
    no nearest-station lookup, so mapping a market to a station would be our job. The team also
    shipped their first frontend change: an empty <strong>WISCONET</strong> tab on the Market
    Profile, alongside Summary, Management, Vendors, Accessibility, and Community, deliberately
    left unmerged so Phase 3 could build directly on it.
  </p>
  <p><strong>Delivered.</strong> A proposal report from each team (current state, and what needs fixing or introducing), committed to the backend repo, plus the two frontend placeholders.</p>

  <h3 class="h2">Phase 3: Data Cleaning and Feature Integration</h3>
  <p>
    <strong>Goal.</strong> The first build phase. Each team turns its Phase 2 proposal into real
    changes, through issues, feature branches off <code>dev</code>, and reviewed merge requests.
  </p>

  <p><strong>Project A: clean and extend the database.</strong> Every change was written as a Rails migration and run archive-first, with row counts recorded and reconciled at each step.</p>
  <ul>
    <li><strong>Cleaned <code>users</code>.</strong> Deleted rows where every column but the primary key was empty, then moved every account whose <code>indiv_or_org</code> was not one of the three valid types into a new <code>archived_users</code> table, in a single copy, verify, delete transaction.</li>
    <li><strong>Archived the orphans.</strong> Created <code>archived_sales_slips</code>, <code>archived_visitor_counts</code>, and <code>archived_market_profiles</code>, moved the orphaned rows into them with their original ids preserved, and confirmed each live table plus its archive matched the starting total and that no orphans remained.</li>
    <li><strong>Designed the foreign keys.</strong> For each of the 38 relationships, decided whether it is real or legacy, what it references, its on-delete behavior (RESTRICT, CASCADE, or SET NULL, with reasoning for the contested ones), and whether it may be null, and recorded what blocks each constraint today. This became the <code>foreign_key_design_report.md</code> that future migrations are written from.</li>
  </ul>

  <p><strong>Project B: integrate Wisconet into the Market Profile.</strong></p>
  <ul>
    <li><strong>Resolved each market to a station.</strong> Pulled the station list (around 80 stations, as GeoJSON), read each market's latitude and longitude from <code>profiles</code>, rejected values outside Wisconsin's range, and found the nearest station with the haversine formula, storing the distance and returning a clean "no answer" for markets without a usable location or beyond a set distance.</li>
    <li><strong>Pulled the soil metrics.</strong> Chose shallow-depth soil temperature and soil moisture readings that growers act on, handled stations without soil probes, and exposed the result through one new backend endpoint under <code>app/controllers/api/v1/</code>, cached hourly per station and with a timeout so a Wisconet outage can never break a Market Profile page.</li>
    <li><strong>Filled in the WISCONET tab.</strong> The tab shows the readings in plain units, says which station they came from, how far away it is, and when the reading was taken in local time, and handles loading, no location, no nearby station, and service unavailable states.</li>
  </ul>
  <p><strong>Delivered.</strong> A cleaned and extended database with four archive tables and a foreign key design; a working WISCONET tab backed by a cached station-resolution and metrics endpoint. All of it delivered as merge requests into <code>dev</code>.</p>

  <h3 class="h2">Phase 4: Data Analytics and Usability Testing</h3>
  <p>
    <strong>Goal.</strong> Turn each team's data into insight that staff and markets can use,
    then put everything built across the program in front of real users and test it thoroughly.
  </p>

  <p><strong>Part 1: Propose the visualizations.</strong>
    Each team reviewed proposed analytics for its platform. For the Admin Dashboard, nine
    visualizations were proposed from the team's own Phase 2 findings; the team gave a pursue or
    do-not-pursue verdict on each with evidence, added what was missing, and named what the data
    cannot honestly support. The proposals were taken to the Market and Research team, whose
    input on what users and stakeholders need decided the final set.
  </p>

  <p><strong>Part 2: Build the agreed visualizations.</strong>
    For the Admin Dashboard, the team built a single admin-only metrics endpoint that computes
    every number in the database and reads live tables only, checked each figure by hand against
    the database, and timed it. On the frontend they filled in the Phase 2 placeholder page with
    titled, sourced charts covering the account roster, engagement by recency, the onboarding
    funnel, submission volume over time, profile completeness, instrument adoption, geographic
    coverage, and a data quality flags table, each with loading, empty, and error states. A
    separate, clearly marked <strong>Archived Data</strong> view accounts for everything Phase 3
    moved out, why, and by which migration, and is never added to the live counts. The Wisconet
    team built the agreed analytics into the Market Profile the same way.
  </p>

  <p><strong>Part 3: Usability evaluation.</strong>
    The features from both projects were evaluated with members of the Kaufman Lab, and with
    markets where feasible, as the end users of much of this data. Feedback was captured as what
    worked, what confused people, and what should change.
  </p>

  <p><strong>Part 4: Functionality testing.</strong>
    Every development from the earlier phases was tested again across both projects: the data
    cleaning, the archive tables, the Wisconet integration, and the analytics, including edge
    cases and unexpected input. Issues found were logged and worked through the standard
    issue-to-PR flow.
  </p>
  <p><strong>Delivered.</strong> An agreed analytics and visualization set implemented in both the Admin Dashboard and the Market Profile, plus usability feedback and functionality test results.</p>

  <h3 class="h2">Phase 5: Documentation and Handoff</h3>
  <p>
    <strong>Goal.</strong> Capture everything that was built and the reasoning behind it, so the
    next cohort or team can pick it up cleanly.
  </p>
  <p>
    <strong>What happened.</strong> Each team documented its own project: the changes made to the
    database or the platform, how the features work, and what a future developer needs to extend
    them. They described the whole path from investigation to proposal to implementation, so the
    reasoning lives alongside the code, and reflected honestly on the experience. Open issues,
    known limitations, and unfinished ideas were recorded for whoever continues the work.
  </p>
  <p><strong>Delivered.</strong> A final report from each team covering the process, what was built and how it works, and reflections and recommendations.</p>

  <!-- 6. Outcomes -->
  <h2 class="h1">6.&nbsp;&nbsp;Planned Against Delivered</h2>

  <h3 class="h2">6a.&nbsp;&nbsp;Outcomes</h3>
  <table>
    <thead>
      <tr><th style="width:34%">Anticipated outcome</th><th>What was delivered</th></tr>
    </thead>
    <tbody>
      <tr>
        <td>A cleaner, more reliable database backing the Admin Dashboard</td>
        <td>Empty and untyped accounts removed from <code>users</code>; orphaned profiles, sales slips, and visitor counts moved to archive tables with ids preserved; a foreign key design covering all 38 relationships. All changes made as migrations, archive-first, with reconciled counts.</td>
      </tr>
      <tr>
        <td>The Wisconet API integrated into the Market Profile</td>
        <td>A WISCONET tab showing soil temperature and moisture from each market's nearest station, with station name, distance, and local timestamp, served through a cached backend endpoint that fails gracefully.</td>
      </tr>
      <tr>
        <td>Meaningful analytics and visualizations in both platforms</td>
        <td>An Admin Dashboard of live-data charts and a separate Archived Data view; agreed analytics in the Market Profile. Both shaped by the Market and Research team and validated in usability evaluation.</td>
      </tr>
    </tbody>
  </table>

  <h3 class="h2">6b.&nbsp;&nbsp;Deliverables</h3>
  <table>
    <thead>
      <tr><th style="width:12%">Phase</th><th style="width:44%">Planned deliverable</th><th>Status</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>0</strong></td><td>Repository access, both apps running locally, team communication in place</td><td>Delivered</td></tr>
      <tr><td><strong>1</strong></td><td>Current State Understanding Report for both repositories</td><td>Delivered by each student, as merge requests in both repos</td></tr>
      <tr><td><strong>2</strong></td><td>Data source investigation proposal from each team</td><td>Delivered by both teams, plus the two frontend placeholders</td></tr>
      <tr><td><strong>3</strong></td><td>A cleaned and extended database; a new Market Profile tab integrating Wisconet data</td><td>Delivered</td></tr>
      <tr><td><strong>4</strong></td><td>Agreed analytics and visualizations implemented in each platform; usability feedback and functionality test results</td><td>Delivered</td></tr>
      <tr><td><strong>5</strong></td><td>Final documentation and a handoff report from each team</td><td>Delivered</td></tr>
    </tbody>
  </table>

  <h3 class="h2">6c.&nbsp;&nbsp;Success Criteria</h3>
  <table>
    <thead>
      <tr><th style="width:40%">Criterion</th><th>Assessment</th></tr>
    </thead>
    <tbody>
      <tr><td>Build work completed and merged through the issue-branch-PR workflow</td><td>Met. Every phase from Phase 1 onward was delivered on feature branches off <code>dev</code> and reviewed as merge requests.</td></tr>
      <tr><td>Data quality improved without breaking existing functionality</td><td>Met. Cleaning was archive-first and reconciled by row count, nothing was lost irrecoverably, and Phase 4 retested the result.</td></tr>
      <tr><td>Wisconet integration and analytics work reliably and are validated</td><td>Met. Both were covered by the Phase 4 usability evaluation and functionality testing.</td></tr>
      <tr><td>Work clearly documented for future developers</td><td>Met. Reports from every phase sit in <code>wiscurds/</code> in the repositories, alongside the Phase 5 final reports.</td></tr>
      <tr><td>Student growth in technical skills, collaboration, and teamwork</td><td>Met. Students moved from first-time setup to shipping reviewed database migrations, API integrations, and dashboards, working in pairs on shared branches.</td></tr>
    </tbody>
  </table>

  <!-- 7. What carries forward -->
  <h2 class="h1">7.&nbsp;&nbsp;What the Program Leaves Behind</h2>
  <ul>
    <li><strong>In the application:</strong> a cleaner live database, four archive tables, an Admin Dashboard with an Archived Data view, and a working WISCONET tab on every Market Profile.</li>
    <li><strong>In the repositories:</strong> the <code>wiscurds/</code> reports from every phase, including the database current state report, the foreign key design, the visualization review, the Wisconet investigation, and each team's final report. Together they explain not only what was built but why.</li>
    <li><strong>Ready for the next team:</strong> the foreign key design sets out which constraints can be added today and which are blocked on further cleanup or code changes, giving a clear starting point for future database work.</li>
    <li><strong>On F2F Academy:</strong> the Project Milestones page, the Development Structure Overview, and the full set of phase task guides, reusable as a template for the next cohort.</li>
  </ul>

  <!-- 8. Contacts -->
  <h2 class="h1">8.&nbsp;&nbsp;Points of Contact</h2>
  <ul>
    <li><strong>Kaufman Lab Directors:</strong> Alfonso Morales (morales1@wisc.edu), Edna Ledesma (eledesma@wisc.edu)</li>
    <li><strong>F2F Development Professional Lead:</strong> Garrett Smith (garrett.smith@wisc.edu)</li>
    <li><strong>F2F Development Student Lead:</strong> Abanish Khatry (akhatry@wisc.edu)</li>
  </ul>

  <p class="footer">F2F Academy &middot; WISCURDS 2026 Final Program Report</p>

</body>
</html>
"""

CSS_CONTENT = """
@page {
  size: Letter;
  margin: 19mm 22mm 22mm 22mm;
  @bottom-center {
    content: counter(page);
    font-family: Arial, 'Helvetica Neue', sans-serif;
    font-size: 8.5pt;
    color: #9B7D2E;
  }
}
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: Arial, 'Helvetica Neue', sans-serif;
  font-size: 10.5pt;
  color: #4A4540;
  line-height: 1.6;
  background: #FFFFFF;
}
.title-block {
  margin-bottom: 8pt;
  padding-bottom: 6pt;
  border-bottom: 2pt solid #C8BFA8;
}
.brand {
  font-family: Georgia, 'Times New Roman', serif;
  font-size: 30pt;
  font-weight: 700;
  color: #2B2722;
  margin-bottom: 4pt;
}
.subtitle { font-size: 11pt; color: #9B7D2E; letter-spacing: 0.02em; }
.info-table { width: 100%; border-collapse: collapse; margin: 12pt 0 18pt; font-size: 9.5pt; }
.info-table td { border: 1pt solid #C8BFA8; padding: 5pt 9pt; vertical-align: top; }
.info-label { width: 22%; background: #F5EED8; color: #9B7D2E; font-weight: 700; }
.info-value { background: #FFFFFF; color: #4A4540; }
.h1 {
  font-family: Georgia, 'Times New Roman', serif;
  font-size: 15.5pt;
  font-weight: 700;
  color: #2B2722;
  margin-top: 20pt;
  margin-bottom: 6pt;
  padding-bottom: 4pt;
  border-bottom: 2pt solid #C8BFA8;
  break-after: avoid;
}
.h2 {
  font-family: Georgia, 'Times New Roman', serif;
  font-size: 12pt;
  font-weight: 700;
  color: #9B7D2E;
  margin-top: 13pt;
  margin-bottom: 5pt;
  break-after: avoid;
}
p { margin-bottom: 8pt; }
code {
  font-family: 'Courier New', Courier, monospace;
  font-size: 9pt;
  color: #2B2722;
  background: #F5EED8;
  padding: 0.5pt 2.5pt;
  border-radius: 2pt;
}
ul, ol { padding-left: 20pt; margin-bottom: 10pt; }
li { margin-bottom: 4pt; }
table { width: 100%; border-collapse: collapse; font-size: 9.5pt; margin: 10pt 0 16pt; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
thead tr { background: #1E1C1A; color: #FFFFFF; }
th { padding: 6pt 9pt; text-align: left; font-weight: 700; border: 1pt solid #C8BFA8; }
td { padding: 6pt 9pt; border: 1pt solid #C8BFA8; color: #4A4540; vertical-align: top; }
tbody tr:nth-child(even) td { background: #F7F4EC; }
.footer {
  margin-top: 26pt;
  padding-top: 8pt;
  border-top: 2pt solid #C8BFA8;
  text-align: center;
  font-size: 9pt;
  font-style: italic;
  color: #9B7D2E;
}
"""

if __name__ == "__main__":
    output = os.path.abspath(OUTPUT_PATH)
    HTML(string=HTML_CONTENT).write_pdf(
        output,
        stylesheets=[CSS(string=CSS_CONTENT)],
    )
    print(f"PDF written to: {output}")
