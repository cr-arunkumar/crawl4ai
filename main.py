import asyncio
import os
import base64
from crawl4ai import AsyncWebCrawler, CacheMode, CrawlResult, CrawlerRunConfig, BrowserConfig
import time
from crawl4ai.async_configs import GeolocationConfig

async def main():
    async with AsyncWebCrawler(config=BrowserConfig(headless=True)) as crawler:
        result:CrawlResult = await crawler.arun(
            url="https://www.google.com/search?q=koren beauty",
            # cache_mode=CacheMode.BYPASS,
            config=CrawlerRunConfig(
                screenshot=True,
                locale="ja",# Korean-ko, English-en, Hindi-hi, Japanese-ja, Chinese-zh,
                delay_before_return_html=3
            )
        )
        
        if result.success:
            print(f"Markdown length: {len(result.markdown.raw_markdown)}")
            
            screenshot_dir = os.path.join("screenshot")
            os.makedirs(screenshot_dir, exist_ok=True)
            
            if result.screenshot:
                timestamp_ms = int(time.time() * 1000)
                screenshot_path = f"{timestamp_ms}_screenshot.png"
                screenshot_path = os.path.join(screenshot_dir, screenshot_path)
                with open(screenshot_path, "wb") as f:
                    f.write(base64.b64decode(result.screenshot))
                    
                print(f"Screenshot saved to: {screenshot_path}")
                
        else:
            print(f"Crawling failed: {result.error_message if hasattr(result, 'error_message') else 'Unknown error'}")

if __name__ == "__main__":
    asyncio.run(main())