"""アプリケーション全体で使う設定（パスやモデル名）を定義するモジュール。

このモジュールは以下を提供します:
- プロジェクトルートやデータ/レポート/Chroma DB のパス
- 使用する LLM と埋め込みモデルの識別子
- `.env` ファイルから環境変数を読み込む（必要に応じて）

必要があればここで定義された値を変更して運用してください。
"""

from pathlib import Path
from dotenv import load_dotenv

# .env がプロジェクトルートや実行ディレクトリにあればこれで読み込まれます。
load_dotenv()

# プロジェクトのルートディレクトリ（このファイルの親の親）
ROOT_DIR = Path(__file__).resolve().parent.parent

# 各種ファイル/ディレクトリのパス設定
DATA_PATH = ROOT_DIR / "data" / "terms.txt"      # 用語一覧等の入力データ
REPORT_PATH = ROOT_DIR / "reports" / "report.md"  # レポート出力先ファイル
CHROMA_DIR = ROOT_DIR / "chroma_db"               # ChromaDB の格納ディレクトリ

# 使用するモデルの識別子（必要に応じて変更してください）
LLM_MODEL = "gemini-2.5-flash"                     # LLM のモデル名
EMBEDDING_MODEL = "models/gemini-embedding-001"     # 埋め込みモデルの識別子