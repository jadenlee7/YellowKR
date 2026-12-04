"""2026-12-04: never glue a Korean particle to a link, bare domain or #hashtag (it breaks the Telegram auto-link)."""
import asyncio

from telegram import Bot

from src.link_spacing import install_ptb, space_after_links


def test_helper():
    assert space_after_links("yellow.com에서 확인") == "yellow.com 에서 확인"
    assert space_after_links("https://x.com/Yellow__Korea에서") == "https://x.com/Yellow__Korea 에서"
    assert space_after_links("#Yellow에서") == "#Yellow 에서"
    assert space_after_links("v1.2 버전, Node.js 설치") == "v1.2 버전, Node.js 설치"


def test_install_ptb_spaces_bot_api_payloads():
    seen = {}

    async def fake_post(self, endpoint, data=None, *a, **k):
        seen[endpoint] = dict(data)
        return True

    Bot._post = fake_post
    assert install_ptb() is True
    assert install_ptb() is True  # idempotent
    bot = Bot.__new__(Bot)
    asyncio.run(Bot._post(bot, "sendMessage", {"text": "yellow.com에서"}))
    asyncio.run(Bot._post(bot, "sendPhoto", {"caption": "#Yellow에서"}))
    asyncio.run(Bot._post(bot, "sendMessage", {"text": "yellow.com에서", "entities": [1]}))
    assert seen["sendPhoto"]["caption"] == "#Yellow 에서"
    assert seen["sendMessage"]["text"] == "yellow.com에서"  # explicit entities left untouched (last call)
