# Reflection

I found Playwright easier to set up and use. The pytest fixture gives me a page object directly, and playwright's locators and auto-waiting made the tests feel shorter. Selenium was not too hard with Chrome, but Safari took more setup because I had to enable remote automation before WebDriver could control it.

Before this assignment, I had used both Selenium and Playwright mostly for web scraping instead of formal E2E testing. I first learned Selenium because, at that time, Playwright was either not available yet or not as popular. Later, playwright became much more common, especially now that it connects well with modern tools like MCP and large language model workflows. After this assignment, I can see why people like Playwright more: the code feels cleaner and the waiting behavior is easier to work with.

The hardest test for me was the pagination test. At first I expected clicking Next and then Previous to return the same first page product list. However, Demoblaze did not behave that way right away, so I had to read the page JavaScript and check the API behavior to understand what was happening. That made the test harder than a normal click-and-assert test.

I noticed a real difference between Chrome and Safari. Chrome handled normal Selenium `.click()` calls pretty well. Safari was more sensitive with the Bootstrap modals and some links; sometimes the click happened but the modal or page change did not work as expected. I fixed that by using a small JavaScript click helper for Selenium.

I got stuck for more than 15 minutes on the Safari run. The tests worked in Chrome, but Safari had failures around signup, login, and product clicks. I got unstuck by running smaller test cases first, finding that Safari click behavior was the issue, and then changing the Page Object method instead of changing every test.

After writing these tests, I would personally choose Playwright for my next project. Selenium is still useful, but for me Playwright was easier to write and debug. For most elements Playwright made the test code easier for me to read and maintain.
