"""RAG（Retrieval-Augmented Generation）用のユーティリティ。

このモジュールはテキストからベクトルストア（Chroma）を構築する関数と、
ベクトルストアから類似文書を検索して結合する関数を提供します。
"""

from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from app.config import CHROMA_DIR, EMBEDDING_MODEL


def build_vectorstore(text: str) -> Chroma:
    """テキストから Chroma ベクトルストアを構築して返す。

    引数:
        text: 大きな入力テキスト（ファイル全体など）

    処理の流れ:
        1. テキストをチャンクに分割（`RecursiveCharacterTextSplitter`）
        2. 各チャンクを `Document` に変換してメタデータを付与
        3. 埋め込みを計算して `Chroma` に保存

    戻り値:
        persist_directory に永続化した `Chroma` インスタンス
    """

    # チャンクサイズとオーバーラップはここで設定。必要に応じて調整してください。
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)

    # テキストを分割してチャンクのリストを作る
    chunks = splitter.split_text(text)

    # 各チャンクを Document に変換し、簡易的なメタデータを付与する
    docs = [
        Document(
            page_content=chunk,
            metadata={"source": "terms.txt"}
        )
        for chunk in chunks
    ]

    # 埋め込みモデルの初期化（`app.config` で指定したモデルを使用）
    embeddings = GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL,
    )

    # Chroma にドキュメントと埋め込みを渡してコレクションを作成・永続化する
    vectorstore = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=str(CHROMA_DIR),
        collection_name="terms_review",
    )

    return vectorstore


def retrieve(vectorstore: Chroma, query: str, k: int = 4) -> str:
    """ベクトルストアからクエリに類似した上位 k 件の文書を取得して返す。

    引数:
        vectorstore: 検索対象の `Chroma` インスタンス
        query: 検索クエリ文字列
        k: 取得する文書数（デフォルトは 4）

    戻り値:
        見つかった文書を区切り線 (`---`) で連結した文字列。結果がなければ日本語のメッセージを返す。
    """

    # 類似度検索を実行
    docs = vectorstore.similarity_search(query, k=k)

    # 見つからない場合はユーザ向けメッセージを返す
    if not docs:
        return "関連する情報が見つかりませんでした。"

    # 見つかったドキュメントの本文を結合して返す
    return "\n\n---\n\n".join(doc.page_content for doc in docs)
