---
layout: default
title: Home
---

<div style="display: flex; align-items: center; gap: 24px; margin-bottom: 24px;">
  <img src="{{ site.baseurl }}/assets/f2f-icon.png" alt="FEAST icon" width="120" height="120" style="border-radius: 12px; flex-shrink: 0;">
  <div>
    <h1 style="margin: 0; border: none; padding: 0;">F2F Academy</h1>
    <p style="margin: 8px 0 0; font-size: 1.125rem; color: var(--fg-2);">Onboarding curriculum for student developers joining the <a href="https://farm2facts.org/" target="_blank" rel="noopener noreferrer">Farm2Facts</a> project. Students work through scaffolded guides with LLM-assisted development, progressing from environment setup to independent contributions.</p>
  </div>
</div>

## Project Info

Farm2Facts is a UW-Madison initiative that supports farmers markets by collecting vendor, attendance, and sales data and modeling food access across communities. The platform allows market organizations to submit data through a web application, which feeds a simulation backend used to analyze and visualize food equity across the region. Student developers contribute directly to the two-repo application -- a Vue 3 frontend and a Rails 6.1 + MySQL backend.

**Our Platform:** <a href="https://account.farm2facts.org/app/" target="_blank" rel="noopener noreferrer">Farm2Facts App</a>

## Ongoing Program

<details class="program-block program-wiscurds-spring-2027" open>
  <summary class="program-block-header">
    <div class="program-eyebrow">Program</div>
    <div class="program-name">WISCURDS (Spring 2027)</div>
  </summary>
  <div class="program-block-body">
    <div class="task-card-grid">
      <details class="task-card">
        <summary>Project 1: Admin Dashboard</summary>
        <div class="card-body">
          <table>
            <thead>
              <tr><th>Sprint</th><th>Title</th><th>Assignees</th><th>Released Date</th><th>Expected Completion Date</th></tr>
            </thead>
            <tbody>
              <tr>
                <td>Sprint 1</td>
                <td>
                  <ul>
                    <li><a href="https://git.doit.wisc.edu/at-trad/farm2facts-frontend/-/work_items/4" target="_blank" rel="noopener noreferrer">Admin Dashboard: download each chart and export the dashboard as a PDF</a></li>
                    <li><a href="https://git.doit.wisc.edu/at-trad/farmers-coalition/-/work_items/1" target="_blank" rel="noopener noreferrer">Admin Dashboard: choose a time range for the whole dashboard and for each chart</a></li>
                  </ul>
                </td>
                <td>
                  <ul>
                    <li>Yahia</li>
                    <li>Aditya</li>
                  </ul>
                </td>
                <td class="date-cell">Dec 21, 2026</td>
                <td class="date-cell">Jan 4, 2027</td>
              </tr>
            </tbody>
          </table>
        </div>
      </details>
      <details class="task-card">
        <summary>Project 2: API Integration</summary>
        <div class="card-body">
          <table>
            <thead>
              <tr><th>Phase</th><th>Title</th><th>Assignees</th><th>Released Date</th><th>Expected Completion Date</th></tr>
            </thead>
            <tbody>
              <tr>
                <td>Phase 1</td>
                <td><a href="https://git.doit.wisc.edu/at-trad/farmers-coalition/-/work_items/2" target="_blank" rel="noopener noreferrer">Wisconet soil readings for Individual Producer profiles</a></td>
                <td>Soham</td>
                <td class="date-cell">Dec 21, 2026</td>
                <td class="date-cell">Jan 4, 2027</td>
              </tr>
            </tbody>
          </table>
        </div>
      </details>
    </div>
  </div>
</details>

## Core Materials

<div class="card-grid">
  <a href="STUDENT_ONBOARDING_PLAN">
    <p class="card-title">Onboarding Steps</p>
    <p class="card-desc">Start here. Git and GitLab concepts, links to both repos, database access details, and everything you need before writing any code.</p>
  </a>
  <a href="taskList/wiscurds-development-structure">
    <p class="card-title">Development Structure Overview</p>
    <p class="card-desc">A visual overview of how Farm2Facts is built: the tech stack, who uses the platform, and how data moves through it.</p>
  </a>
  <a href="docs/guides/">
    <p class="card-title">Workflow Guides</p>
    <p class="card-desc">How we work: the issue-branch-PR process, Git workflow rules, and PR guidelines.</p>
  </a>
  <a href="references/">
    <p class="card-title">Study Materials</p>
    <p class="card-desc">Central index of study resources mapped to each sprint. Links to readings, documentation, and reference material interns should go through alongside their sprint tasks.</p>
  </a>
</div>

## Completed Programs

<details class="program-block program-laser" open>
  <summary class="program-block-header">
    <div class="program-eyebrow">Program</div>
    <div class="program-name">LASER (Summer 2026)</div>
  </summary>
  <div class="program-block-body">
    <ul class="program-details">
      <li><strong>Status:</strong> Completed</li>
      <li><strong>Documentation:</strong> <code>KaufmanLab/Farm2Facts/DevelopmentTeam/LASERProgram/</code></li>
    </ul>
    <!-- Curriculum & Tasks card hidden now that the program is complete. The page itself
         is still published at /taskList/curriculum-task-list. Restore this block to show it again.
    <div class="card-grid">
      <a href="{{ site.baseurl }}/taskList/curriculum-task-list">
        <p class="card-title">Curriculum & Tasks</p>
        <p class="card-desc">Central task index -- sprint themes, task breakdowns, and full task guide links, with related classes and topics tracked per sprint.</p>
      </a>
    </div>
    -->
  </div>
</details>

<details class="program-block program-wiscurds" open>
  <summary class="program-block-header">
    <div class="program-eyebrow">Program</div>
    <div class="program-name">WISCURDS (Fall 2026)</div>
  </summary>
  <div class="program-block-body">
    <ul class="program-details">
      <li><strong>Status:</strong> Completed</li>
      <li><strong>Documentation:</strong> <code>KaufmanLab/Farm2Facts/DevelopmentTeam/WISCURDSProgram/</code></li>
    </ul>
    <!-- Program cards hidden now that the program is complete. The pages themselves are
         still published at /taskList/wiscurds-key-milestones and /taskList/wiscurds-phase-tasks.
         Restore this block to show them again.
    <div class="card-grid is-stacked">
      <a href="{{ site.baseurl }}/taskList/wiscurds-key-milestones">
        <p class="card-title">Project Milestones</p>
        <p class="card-desc">The program as a series of phases. What each phase covers, what you are expected to complete before moving on, and the deliverables and success criteria for the program as a whole.</p>
      </a>
      <a href="{{ site.baseurl }}/taskList/wiscurds-phase-tasks">
        <p class="card-title">Tasks by Phase</p>
        <p class="card-desc">The task guide for each phase, published as that phase begins. The "what do I actually do" companion to Project Milestones.</p>
      </a>
    </div>
    -->
  </div>
</details>

## Points of contact:

- **Kaufman Lab Directors:**
  - Alfonso Morales -- [morales1@wisc.edu](mailto:morales1@wisc.edu)
  - Edna Ledesma -- [eledesma@wisc.edu](mailto:eledesma@wisc.edu)
- **F2F Development Professional Lead:** Garrett Smith -- [garrett.smith@wisc.edu](mailto:garrett.smith@wisc.edu)
- **F2F Development Student Lead:** Abanish Khatry -- [akhatry@wisc.edu](mailto:akhatry@wisc.edu)
