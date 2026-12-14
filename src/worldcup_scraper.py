import argparse

import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By


def build_driver(headless: bool) -> webdriver.Chrome:
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    return webdriver.Chrome(options=options)


def scrape(year: int, headless: bool = True) -> pd.DataFrame:
    driver = build_driver(headless)
    try:
        driver.get(f"https://en.wikipedia.org/wiki/{year}_FIFA_World_Cup")
        rows = driver.find_elements(By.XPATH, '//td[@align="right"]/..')
        matches = [
            {
                "home": row.find_element(By.XPATH, "./td[1]").text,
                "score": row.find_element(By.XPATH, "./td[2]").text,
                "away": row.find_element(By.XPATH, "./td[3]").text,
            }
            for row in rows
        ]
    finally:
        driver.quit()
    return pd.DataFrame(matches).assign(year=year)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--year", type=int, default=1982)
    parser.add_argument("--show-browser", action="store_true")
    args = parser.parse_args()
    df = scrape(args.year, headless=not args.show_browser)
    output = f"worldcup_{args.year}.csv"
    df.to_csv(output, index=False)
    print(f"{len(df)} partidos guardados en {output}")
