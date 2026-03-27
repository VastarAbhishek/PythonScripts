import os
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from PIL import ImageGrab

# List of URLs to test
URLS = [
    "https://about.ads.microsoft.com/en",
    "https://about.ads.microsoft.com",
    "https://about.ads.microsoft.com/es",
    "https://about.ads.microsoft.com/de",
    "https://about.ads.microsoft.com/fr",
    "https://about.ads.microsoft.com/en-us",
    # "https://about.ads.microsoft.com/en-nz",
    # "https://about.ads.microsoft.com/en-ca",
    # "https://about.ads.microsoft.com/fr-fr",
    # "https://about.ads.microsoft.com/es-ar",
    # "https://about.ads.microsoft.com/en-uk",
    # "https://dev-about.ads.microsoft.com",
    # "https://stage-about.ads.microsoft.com",
    # "https://qa-about.ads.microsoft.com"
]

# Create dated folder for today's screenshots
run_date = datetime.now().strftime("%Y-%m-%d-%H-%M")
screenshots_folder = f"smoke_test_screenshots_{run_date}"

if not os.path.exists(screenshots_folder):
    os.makedirs(screenshots_folder)

print(f"=== Screenshot Session Started ===")
print(f"Date: {run_date}")
print(f"Folder: {screenshots_folder}")
print(f"Total URLs to test: {len(URLS)}\n")

# Chrome options
chrome_options = Options()
chrome_options.add_argument("--window-size=1920,1080")
chrome_options.add_argument("--start-maximized")

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

successful_screenshots = 0
failed_screenshots = 0

try:
    for index, url in enumerate(URLS, 1):
        try:
            print(f"[{index}/{len(URLS)}] Opening: {url}")
            driver.get(url)

            # Wait for page load
            time.sleep(5)

            # Create safe filename from URL
            url_clean = url.replace("https://", "").replace("http://", "").replace("/", "_").replace(".", "_")
            timestamp = datetime.now().strftime("%Y-%m-%d")
            screenshot_filename = f"{index:02d}_{url_clean}_{timestamp}.png"
            screenshot_path = os.path.join(screenshots_folder, screenshot_filename)

            # Capture entire screen including Windows taskbar
            print(f"  → Capturing screenshot...")
            screen_capture = ImageGrab.grab()
            screen_capture.save(screenshot_path)
            
            # Verify the file was created
            if os.path.exists(screenshot_path):
                file_size = os.path.getsize(screenshot_path)
                print(f"  ✓ Screenshot saved!")
                print(f"    File: {screenshot_filename}")
                print(f"    Size: {file_size} bytes\n")
                successful_screenshots += 1
            else:
                print(f"  ✗ Failed to save screenshot\n")
                failed_screenshots += 1

        except Exception as e:
            print(f"  ✗ Error processing URL: {e}\n")
            failed_screenshots += 1

except Exception as e:
    print(f"✗ Critical error occurred: {e}")

finally:
    driver.quit()
    print("\n=== Screenshot Session Completed ===")
    print(f"✓ Successful: {successful_screenshots}")
    print(f"✗ Failed: {failed_screenshots}")
    print(f"Total: {successful_screenshots + failed_screenshots}/{len(URLS)}")
    print(f"Browser closed.")