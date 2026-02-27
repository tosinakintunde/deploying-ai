
from langchain.tools import tool
import requests
import json
from utils.logger import get_logger

_logs = get_logger(__name__)


# Defining the tool "get_bible_passages using the name of the book, the chapter and the verse"
@tool
def get_bible_passages(book: str, chapter: int, verse: int) -> str:
    """
    An API call to the Bible service is made.
    The API call is to https://bible-api.com
    and takes three parameters: book, chapter, and verse.

    Example values:
    book: "John", "Romans", "Psalms"
    chapter: 3
    verse: 16
    """
    _logs.debug(f'Getting Bible passage for {book} {chapter}:{verse}')
    response = get_bible_from_service(book, chapter, verse)
    passage = get_bible_from_response(book, chapter, verse, response)
    _logs.debug(f'Bible result: {passage}')
    return passage


def get_bible_from_service(book: str, chapter: int, verse: int):
    url = f"https://bible-api.com/{book.lower()}+{chapter}:{verse}"
    response = requests.get(url)
    return response


def get_bible_from_response(book: str, chapter: int, verse: int, response: requests.Response) -> str:
    resp_dict = json.loads(response.text)

    # bible-api.com uses "text", not "data" -> "content"
    content = resp_dict.get("text", "No passage found.")

    clean = " ".join(content.split())

    passage = f"Bible Passage {book} {chapter}:{verse}: {clean}"
    return passage