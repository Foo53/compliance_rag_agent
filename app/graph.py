"""状態遷移グラフ（ワークフロー）を定義するモジュール。

このモジュールは利用規約チェックのための各ステップをノードとして持つ
`StateGraph` を構築します。各ノードは `ReviewState` を受け取り、
更新された `ReviewState` を返します。
"""

from typing import TypedDict, List, Dict

from langgraph.graph import StateGraph, START, END
from langchain_google_genai import ChatGoogleGenerativeAI

# 設定値・プロンプト・RAG ユーティリティをインポート
from app.config import LLM_MODEL, DATA_PATH, REPORT_PATH
from app.prompts import CHECK_ITEMS, RISK_PROMPT
from app.rag import build_vectorstore, retrieve  # ベクトルストア構築 / 検索


class ReviewState(TypedDict):
    """レビュー時の状態オブジェクトの型定義。

    フィールド:
        - document_text: 検査対象の全文テキスト
        - questions: チェック項目（質問）のリスト
        - findings: 各質問に対する検出結果のリスト（辞書）
        - report: 生成されたレポート本文（マークダウン）
    """
    document_text: str
    questions: List[str]
    findings: List[Dict[str, str]]
    report: str


def load_document(state: ReviewState) -> ReviewState:
    """ドキュメントを読み込み、初期の質問リストと空の findings を設定するノード。

    - `DATA_PATH` から UTF-8 でテキストを読み込む
    - `CHECK_ITEMS` を `questions` にセットする
    """
    text = DATA_PATH.read_text(encoding="utf-8")

    return {
        **state,
        "document_text": text,
        "questions": CHECK_ITEMS,
        "findings": [],
    }


def evaluate_risks(state: ReviewState) -> ReviewState:
    """RAG（Retrieval-Augmented Generation）を用いて各質問のリスク評価を行うノード。

    処理の概要:
    1. ドキュメントからベクトルストアを構築（`build_vectorstore`）
    2. LLM を初期化して各質問に対して関連コンテキストを検索
    3. `RISK_PROMPT` を用いて LLM に問い合わせ、回答を `findings` に蓄積
    """
    vectorstore = build_vectorstore(state["document_text"])

    llm = ChatGoogleGenerativeAI(
        model=LLM_MODEL,
        temperature=0,
    )

    findings = []

    for question in state["questions"]:
        # ベクトルストアから類似するコンテキストを取得
        context = retrieve(vectorstore, question)

        # プロンプトに質問と検索コンテキストを埋め込む
        prompt = RISK_PROMPT.format(
            question=question,
            context=context,
        )

        # LLM に問い合わせて結果を得る
        result = llm.invoke(prompt)

        findings.append(
            {
                "question": question,
                "context": context,
                "result": result.content,
            }
        )

    return {
        **state,
        "findings": findings,
    }


def generate_report(state: ReviewState) -> ReviewState:
    """`findings` からマークダウン形式のレポートを生成してファイルに書き出すノード。

    - `reports` ディレクトリを作成（存在しない場合）
    - 各質問ごとに見出し・LLM の結果・参照コンテキストを整形して出力
    """
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# 利用規約チェックレポート",
        "",
        "## 注意",
        "本レポートは法的助言ではなく、利用規約確認の補助を目的としたものです。",
        "最終判断は弁護士または法務担当者に確認してください。",
        "",
        "## チェック結果",
        "",
    ]

    for i, finding in enumerate(state["findings"], start=1):
        lines.extend(
            [
                f"### {i}. {finding['question']}",
                "",
                finding["result"],
                "",
                "<details>",
                "<summary>参照した関連条文</summary>",
                "",
                finding["context"],
                "",
                "</details>",
                "",
            ]
        )

    report = "\n".join(lines)
    REPORT_PATH.write_text(report, encoding="utf-8")

    return {
        **state,
        "report": report,
    }


def create_graph():
    """StateGraph を構築してコンパイル済みのグラフを返すヘルパー。

    グラフ構成:
        START -> load_document -> evaluate_risks -> generate_report -> END
    """
    graph = StateGraph(ReviewState)

    graph.add_node("load_document", load_document)
    graph.add_node("evaluate_risks", evaluate_risks)
    graph.add_node("generate_report", generate_report)

    graph.add_edge(START, "load_document")
    graph.add_edge("load_document", "evaluate_risks")
    graph.add_edge("evaluate_risks", "generate_report")
    graph.add_edge("generate_report", END)

    return graph.compile()