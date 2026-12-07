import logging
import os

import uvicorn

from .config import build_masker, load, server_options
from .proxy import create_app


def main():
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    settings = load(os.environ.get("LLM_MASK_CONFIG"))
    options = {"secret_tools": settings.secret_tools, "masked_tools": settings.masked_tools}
    if settings.notice is not None:
        options["notice"] = settings.notice
    app = create_app(build_masker(settings), settings.upstream, settings.mode, settings.unmasked_models, **options)
    uvicorn.run(app, access_log=False, log_level="warning", **server_options(settings))


if __name__ == "__main__":
    main()
