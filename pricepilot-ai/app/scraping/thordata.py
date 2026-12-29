class ThordataScraper:
    """Implement using the current Thordata account API documentation.

    Confirm the endpoint, authentication, request body, async task lifecycle,
    credit usage and response schema. Do not infer or hardcode undocumented
    endpoints. Keep credentials server-side.
    """
    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("THORDATA_API_KEY is required")
        self.api_key = api_key

    async def scrape_product(self, url: str) -> dict:
        raise NotImplementedError("Connect this adapter to the documented API contract.")
