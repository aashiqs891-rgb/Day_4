
# ==========================================================
# WEEK 1 - DAY 3: CAPTURE LIVE CRICKET SCORE
# ==========================================================

# ==========================================================
# KEY FUNCTIONALITIES USED
# ==========================================================
#
# 1. Browser Automation
#    - Launching Chromium browser.
#    - Creating a new browser page.
#
# 2. Browser Navigation
#    - Opening the Cricbuzz website using page.goto().
#
# 3. Element Identification
#    - Identifying the live score using a CSS selector.
#    - Using locator() to find the required HTML element.
#
# 4. Dynamic Waiting
#    - Using wait_for_selector() to wait until the score
#      element appears instead of using fixed sleep.
#
# 5. Data Extraction
#    - Using inner_text() to extract the score.
#    - Using nth(0) to select the first matching element.
#
# 6. Screenshot Capture
#    - Using page.screenshot() to save the webpage image.
#
# 7. Exception Handling
#    - Using try-except to handle timeout errors when
#      the score element is not found.
#
# 8. Browser Management
#    - Closing the browser after execution.
#
# ==========================================================


# SECTION 1: IMPORT PLAYWRIGHT
from playwright.sync_api import sync_playwright


# SECTION 2: START PLAYWRIGHT
with sync_playwright() as p:

    # Launch Chromium browser
    browser = p.chromium.launch(headless=False)

    # Create a new browser page
    page = browser.new_page()

    # Open Cricbuzz
    page.goto("https://www.cricbuzz.com")

    # SECTION 3: DEFINE THE SCORE SELECTOR
    score_selector = 'a[href*="/live-cricket-scores/169743"] span.font-medium'

    try:

        # SECTION 4: WAIT FOR THE SCORE ELEMENT
        wait_for_selector = page.wait_for_selector(score_selector)

        # SECTION 5: EXTRACT THE SCORE
        score = page.locator(score_selector).nth(0).inner_text()

        # Print score in terminal
        print("Live Cricket Score:", score)

        # SECTION 6: TAKE SCREENSHOT
        page.screenshot(path="score.png")

        print("Screenshot saved as score.png")

    except TimeoutError:
        print("Live score was not found.")

    # SECTION 7: CLOSE BROWSER
    browser.close()

