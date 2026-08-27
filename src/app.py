"""Main application for Youtube explorer Tool."""
import os
import asyncio
import aiohttp
from dotenv import load_dotenv

load_dotenv()

API = "https://api.proxyscrape.com"
FREE_PROXY_API = "https://api.proxyscrape.com/v4/free-proxy-list/get?request=getproxies&protocol=http&timeout=5000"


async def get_working_proxies() -> list:
    """Fetch a fresh working proxy list from ProxyScrape's free-proxy-list API."""
    async with aiohttp.ClientSession() as session:
        async with session.get(FREE_PROXY_API) as resp:
            text = await resp.text()
    return [line for line in text.strip().split("\n") if line]


async def main():
    proxies = await get_working_proxies()
    print(f"Proinnected {len(proxies)} candidate proxies")
    print("API endpoint:", API)


if __name__ == "__main__":
    asyncio.run(main())
