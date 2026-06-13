from app.graph import create_graph
from app.config import REPORT_PATH


def main():
    app = create_graph()

    result = app.invoke(
        {
            "document_text": "",
            "questions": [],
            "findings": [],
            "report": "",
        }
    )

    print("レポートを生成しました。")
    print(REPORT_PATH)
    print()
    print(result["report"][:500])


if __name__ == "__main__":
    main()