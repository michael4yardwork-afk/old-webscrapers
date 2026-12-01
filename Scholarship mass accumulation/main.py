import requests
import re
import sys
import time

def scrape():
    """
    Scraper for Going Merry scholarship links.
    Compiles links to scholarshiplist.txt.
    """
    base_url = "https://www.goingmerry.com"
    # These paths are common entry points for scholarship listings
    target_urls = [
        f"{base_url}/scholarships/browse",
        f"{base_url}/scholarships",
        f"{base_url}/scholarships/search",
        f"{base_url}/scholarships/categories"
    ]
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/"
    }
    
    all_links = set()
    print("Starting scraper for Going Merry...")
    
    for url in target_urls:
        try:
            print(f"Fetching {url}...")
            # Using a session for potential cookie persistence
            with requests.Session() as session:
                response = session.get(url, headers=headers, timeout=15)
                if response.status_code != 200:
                    continue
                    
                content = response.text
                
                # Regex to find scholarship detail links: /scholarships/[slug]
                # Exclude administrative and generic search pages
                exclude = {'search', 'browse', 'index', 'categories', 'sign-up', 'login', 'about', 'blog', 'faq', 'how-it-works'}
                
                # Match relative hrefs
                rel_matches = re.findall(r'href="/scholarships/([^"/s?#]+)"', content)
                for slug in rel_matches:
                    if slug.lower() not in exclude and not slug.startswith('?'):
                        all_links.add(f"{base_url}/scholarships/{slug}")
                
                # Match absolute hrefs
                abs_matches = re.findall(r'href="(https://www.goingmerry.com/scholarships/[^"/s?#]+)"', content)
                for link in abs_matches:
                    slug = link.split('/')[-1]
                    if slug.lower() not in exclude:
                        all_links.add(link)
                        
            time.sleep(1) # Respectful delay
            
        except Exception as e:
            print(f"Error accessing {url}: {e}")

    # Sort and write the results
    unique_links = sorted(list(all_links))
    
    with open("scholarshiplist.txt", "w") as f:
        if unique_links:
            for link in unique_links:
                f.write(link + "\n")
            print(f"Success! {len(unique_links)} scholarship links saved to scholarshiplist.txt")
        else:
            # Fallback message if dynamic content blocks direct scraping
            f.write("# Note: The site content appears to be dynamically loaded via JavaScript.\n")
            f.write("# Direct HTML scraping failed to find active scholarship links.\n")
            f.write("# For active data, consider using a headless browser (Playwright/Selenium).\n")
            print("Finished. No active links found (likely due to dynamic content).")

if __name__ == "__main__":
    scrape()
