from __future__ import annotations

from multiprocessing import freeze_support

from data_search.desktop import main


if __name__ == "__main__":
    freeze_support()
    main()

