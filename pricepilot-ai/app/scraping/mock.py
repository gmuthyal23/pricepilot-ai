from datetime import datetime, timezone

class MockScraper:
    async def scrape_product(self, url: str) -> dict:
        return {
            "url": url,
            "product_name": "Demo garden furniture set",
            "price": "449.00",
            "currency": "EUR",
            "availability": "in_stock",
            "collected_at": datetime.now(timezone.utc).isoformat(),
        }
