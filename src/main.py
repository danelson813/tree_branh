# tree_branh/src/main.py

from loguru import logger
import requests
from selectolax.lexbor import LexborHTMLParser
from fake_useragent import UserAgent
from src.helpers.utils import create_df, send_2db, create_csv, check_db

url = "https://www.imdb.com/chart/top/?ref_=hm_nv_menu"
ua = UserAgent()
headers = {"User-Agent": ua.random}
response = requests.get(url, headers=headers)
print(response.status_code)
nodes = LexborHTMLParser(response.text)

movies = nodes.css("li.ipc-metadata-list-summary-item")
logger.info(f"Movies: {len(movies)}")


def main(movies_: list) -> list:
    results = []
    for movie in movies_:
        stuff = movie.css_first("div.sc-b4f120f6-6.kprlzj.cli-title-metadata").css(
            "span"
        )
        result = {
            "title": movie.css_first("h3").text(),
            "year": stuff[0].text(),
            "running_time": stuff[1].text(),
            "rating": stuff[2].text(),
        }
        results.append(result)
    return results


if __name__ == "__main__":
    films = main(movies)
    for film in films:
        print(film)
    send_2db(create_df(films))
    create_csv(create_df(films))
    check_db()
