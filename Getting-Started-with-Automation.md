# Getting Started Guide - QA Automation Sandbox

This comprehensive guide will walk you through setting up and using the QA Automation Python Testing repository for the first time.

## Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Initial Setup](#initial-setup)
4. [Configuration](#configuration)
5. [Understanding the Project Structure](#understanding-the-project-structure)
6. [Running Tests](#running-tests)
7. [Common Workflows](#common-workflows)
8. [Writing New Tests](#writing-new-tests)
9. [TestRail Integration](#testrail-integration)
10. [Troubleshooting](#troubleshooting)

---

## Overview

This repository contains example automated tests you can use as a foundation to build your own tests.

Technologies and patterns included:

* **Python 3.12+** – Modern Python programming language
* **Playwright** – For browser and web UI automation
* **Pytest** – Streamlined test runner and assertions
* **TestRail** – (Optional) for test case management integration
* **Page Object Model (POM)** – Encouraged design pattern for scalable, maintainable test code

These tests are intended as a starting point and are fully customizable. You can target any web application you wish, including those running locally (such as RecTrac or WebTrac on `localhost:4034`), or expand to suit your team's requirements.

---

## Prerequisites

Before you begin, ensure you have the following installed on your Windows machine:

### System Requirements

* **Python**: Version 3.12 or higher
* **Operating System**: Windows 11
* **Network Access**: Required for TestRail integration and dependency installation
* **RecTrac/WebTrac**: Local instance running on `localhost:4034` (for running tests)

### Required Software

1. **uv Package Manager** (Python package manager)

    ```powershell
    winget install --id astral-sh.uv
    ```
2. **IDE** (Choose one)

    * Cursor (recommended): `winget install --id Anysphere.Cursor`
    * VS Code: `winget install --id Microsoft.VisualStudioCode`
    * VS Codium: `winget install --id VSCodium.VSCodium`
    
3. **Git Command Line**

    ```powershell
    winget install --id Git.Git
    ```
4. **Git GUI** (Optional, but recommended)

    * SourceTree: `winget install --id Atlassian.Sourcetree`
    

---

## Initial Setup

### Step 1: Set Up Your Project with `uv`

`uv` can create your project folder, initialize a virtual environment, and set up git for you—all in one command!

1. Open PowerShell and navigate to the parent directory where you want your new project folder to live:

    ```powershell
    cd <parent-directory>
    ```

2. Use `uv` to create a new project (this will create a directory, set up a virtual environment, initialize git, and more):

    ```powershell
    uv init <your-project-directory>
    cd <your-project-directory>
    ```

    This command will:

    * Create a new project directory (if it doesn't exist)
    * Set up a new Python virtual environment (`.venv`)
    * Initialize a local Git repository
    * Generate a `.gitignore` file
    * Create a starter `pyproject.toml`
    * Ensure your environment is ready for Python development

### Step 2: Add Playwright and Install Project Dependencies

First, add Playwright as a dependency:

```powershell
uv add playwright
```

This will update your `pyproject.toml` and install Playwright for you.

Next, install (or sync) all of your project dependencies:

```powershell
uv sync
```

This will:

* Install all Python packages specified in `pyproject.toml`
* Finalize your environment for development

If you need to add other dependencies later, use:

```powershell
uv add <package>
```

### Step 3: Refresh Your IDE

After running `uv sync` (or after the initial `uv venv`), refresh your IDE to recognize the new environment:

**In Cursor/VS Code:**

1. Press `Ctrl + Shift + P`
2. Type "Developer: Reload Window"
3. Press Enter

This ensures your IDE picks up the virtual environment and installed packages.

### Step 4: Install Playwright Browsers

Playwright needs to download browser binaries to run tests:

```powershell
# Make sure you're in the virtual environment (uv sync should activate it)
playwright install
```

This downloads Chromium, Firefox, and WebKit browsers (required for testing).


### Step 5: Generate a Test File Automatically with Playwright Codegen

With Playwright, you can generate tests just by interacting with your web application in a browser. The `playwright codegen` command opens an interactive browser session, records your actions, and generates Python test code.

To try this on the [demo test page](https://trtmn.github.io/playwright_test_page/), run the following command in your terminal:

```powershell
playwright codegen -o test_demo_page.py https://trtmn.github.io/playwright_test_page/
```

- This command will:
  - Open a new browser window.
  - Record your clicks, typing, and navigation as you interact with the page.
  - Output a Python test script (`test_demo_page.py`) in your current directory.

After you're done recording:
- Close the browser window.
- Inspect (and tidy up) the generated `test_demo_page.py` for use in your automated test suite.

For more details on Playwright's codegen features, see the [Playwright CLI documentation](https://playwright.dev/python/docs/codegen).


