from pathlib import Path
import sys

from streamlit.web import cli as stcli

APP_PATH = Path(__file__).resolve().parent / "streamlit_app.py"

sys.argv = ["streamlit", "run", str(APP_PATH)]
sys.exit(stcli.main())
