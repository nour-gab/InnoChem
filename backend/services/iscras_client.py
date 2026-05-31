import asyncio
from typing import Optional

class ISCRASClient:
    BASE_URL = "https://chem-predictor.isc-ras.ru/individual/scco/"

    async def predict_solubility(self, smiles: str, T_kelvin: float, P_mpa: float, timeout_s: float = 15.0) -> Optional[float]:
        try:
            return await asyncio.wait_for(self._playwright_predict(smiles, T_kelvin, P_mpa), timeout=timeout_s)
        except Exception as e:
            print(f"[ISC-RAS] Live call failed: {e}. Using PR-EOS fallback.")
            return None

    async def _playwright_predict(self, smiles: str, T_K: float, P_MPa: float) -> float:
        from playwright.async_api import async_playwright
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto(self.BASE_URL, wait_until="networkidle")
            await page.fill("input[placeholder*='Temperature']", str(round(T_K, 2)))
            await page.fill("input[placeholder*='Pressure']", str(round(P_MPa, 3)))
            smiles_input = page.locator("textarea, input[type='text']").last
            await smiles_input.fill(smiles)
            await page.click("button[type='submit'], input[type='submit']")
            await page.wait_for_selector(".result, #result, [class*='result']", timeout=10000)
            result_text = await page.inner_text(".result, #result, [class*='result']")
            await browser.close()

            import re
            match = re.search(r"[\d.]+(?:e[+-]?\d+)?", result_text, re.IGNORECASE)
            if match:
                return float(match.group())
            raise ValueError(f"Could not parse ISC-RAS result: {result_text!r}")

    def predict_sync(self, smiles: str, T_K: float, P_MPa: float) -> Optional[float]:
        return asyncio.run(self.predict_solubility(smiles, T_K, P_MPa))
