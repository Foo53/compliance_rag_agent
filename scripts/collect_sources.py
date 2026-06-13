from __future__ import annotations

import csv
import re
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from email.message import Message
from html.parser import HTMLParser
from pathlib import Path
from urllib import robotparser
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data_sources"
METADATA_PATH = DATA_DIR / "metadata.csv"
FAILED_PATH = DATA_DIR / "failed_sources.csv"

USER_AGENT = "Mozilla/5.0 (compatible; rag-agent-source-collector/0.2; local research prototype)"
REQUEST_DELAY_SECONDS = 1.0
REQUEST_TIMEOUT_SECONDS = 60

METADATA_FIELDS = [
    "title",
    "category",
    "source_url",
    "file_path",
    "organization",
    "version",
    "published_date",
    "downloaded_at",
    "file_type",
    "notes",
]
FAILED_FIELDS = ["title", "category", "source_url", "organization", "reason"]

ALLOWED_DOMAINS = {
    "www.meti.go.jp",
    "www.soumu.go.jp",
    "www.ppc.go.jp",
    "www.bunka.go.jp",
    "www.cyber.go.jp",
    "www.ipa.go.jp",
    "www.digital.go.jp",
    "developers.openai.com",
    "openai.com",
    "ai.google.dev",
    "cloud.google.com",
    "docs.cloud.google.com",
    "policies.google.com",
    "www.anthropic.com",
    "docs.anthropic.com",
    "platform.claude.com",
    "code.claude.com",
    "learn.microsoft.com",
    "stability.ai",
    "huggingface.co",
}


@dataclass(frozen=True)
class Source:
    title: str
    category: str
    source_url: str
    file_path: str
    organization: str
    version: str = ""
    published_date: str = ""
    notes: str = ""


SOURCES: list[Source] = [
    Source(
        "AI事業者ガイドライン 第1.2版 本編",
        "ai_guidelines",
        "https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/pdf/20260331_1.pdf",
        "data_sources/ai_guidelines/ai_jigyosha_guideline_v1_2_main.pdf",
        "総務省 / 経済産業省",
        "1.2",
        "2026-03-31",
    ),
    Source(
        "AI事業者ガイドライン 第1.2版 別添",
        "ai_guidelines",
        "https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/pdf/20260331_3.pdf",
        "data_sources/ai_guidelines/ai_jigyosha_guideline_v1_2_appendix.pdf",
        "総務省 / 経済産業省",
        "1.2",
        "2026-03-31",
    ),
    Source(
        "AI事業者ガイドライン 第1.2版 チェックリスト 別添7",
        "ai_guidelines",
        "https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/pdf/20260331_5.pdf",
        "data_sources/ai_guidelines/ai_jigyosha_guideline_v1_2_checklist.pdf",
        "総務省 / 経済産業省",
        "1.2",
        "2026-03-31",
    ),
    Source(
        "AI事業者ガイドライン 第1.2版 ワークシート 別添7",
        "ai_guidelines",
        "https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/pdf/20260331_6.xlsx",
        "data_sources/ai_guidelines/ai_jigyosha_guideline_v1_2_worksheet.xlsx",
        "総務省 / 経済産業省",
        "1.2",
        "2026-03-31",
    ),
    Source(
        "AI事業者ガイドライン活用の手引き 案",
        "ai_guidelines",
        "https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/pdf/20260331_9.pdf",
        "data_sources/ai_guidelines/ai_jigyosha_guideline_usage_guide_draft_202603.pdf",
        "総務省 / 経済産業省",
        "案",
        "2026-03",
    ),
    Source(
        "個人情報保護法ガイドラインQ&A",
        "privacy",
        "https://www.ppc.go.jp/personalinfo/faq/APPI_QA/",
        "data_sources/privacy/ppc_guideline_qa.md",
        "個人情報保護委員会",
        "",
        "2025-07-01",
    ),
    Source(
        "AIと著作権 II 解説資料",
        "copyright",
        "https://www.bunka.go.jp/seisaku/chosakuken/pdf/94097701_02.pdf",
        "data_sources/copyright/bunka_ai_copyright_seminar.pdf",
        "文化庁",
    ),
    Source(
        "セキュアなAIシステム開発のためのガイドライン 仮訳",
        "security",
        "https://www.cyber.go.jp/pdf/policy/kokusai/Provisional_Translation_JP_Guidelines_for_Secure_AI_System_Development.pdf",
        "data_sources/security/secure_ai_system_development.pdf",
        "内閣サイバーセキュリティセンター / サイバーセキュリティ戦略本部",
    ),
    Source(
        "AIセーフティに関するレッドチーミング手法ガイド 第1.00版",
        "security",
        "https://www.ipa.go.jp/digital/ai/begoj90000004szb-att/ai_safety_rt_v1.00_ja.pdf",
        "data_sources/security/ipa_ai_safety_red_teaming.pdf",
        "情報処理推進機構",
        "1.00",
    ),
    Source(
        "テキスト生成AIの導入・運用ガイドライン",
        "security",
        "https://www.ipa.go.jp/jinzai/ics/core_human_resource/final_project/2024/f55m8k0000003spo-att/f55m8k0000003svn.pdf",
        "data_sources/security/ipa_genai_operation_guideline.pdf",
        "情報処理推進機構",
    ),
    Source(
        "情報セキュリティ10大脅威 2025 組織編",
        "security",
        "https://www.ipa.go.jp/security/10threats/eid2eo0000005231-att/kaisetsu_2025_soshiki.pdf",
        "data_sources/security/ipa_10_threats_2025_org.pdf",
        "情報処理推進機構",
        "2025",
    ),
    Source(
        "テキスト生成AI利活用におけるリスクへの対策ガイドブック α版",
        "government_ai",
        "https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/c1959599-efad-472e-a640-97ae67617219/fe843dc6/20240610_resources_generalitve-ai-guidebook_01.pdf",
        "data_sources/government_ai/digital_agency_genai_risk_guidebook.pdf",
        "デジタル庁",
        "α版",
        "2024-06-10",
    ),
    Source(
        "行政の進化と革新のための生成AIの調達・利活用に係るガイドライン",
        "government_ai",
        "https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/5fbbbf70-77fc-46be-ae8b-85df7fc57a7e/dfd5cd11/20250918_meeting_ai-advisory_guideline_08.pdf",
        "data_sources/government_ai/digital_agency_genai_procurement_guideline.pdf",
        "デジタル庁 / デジタル社会推進会議幹事会",
        "DS-920",
        "2025-05-27",
    ),
    Source(
        "データ利活用・データスペースガイドブック 第2.1版",
        "data_governance",
        "https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/data-utilization-and-data-spaces-guidebook.pdf",
        "data_sources/data_governance/ipa_data_utilization_dataspaces_guidebook.pdf",
        "情報処理推進機構",
        "2.1",
    ),
    Source(
        "OpenAI Terms and Policies",
        "service_terms",
        "https://openai.com/policies/",
        "data_sources/service_terms/openai/openai_policies_index.md",
        "OpenAI",
    ),
    Source(
        "OpenAI Usage Policies",
        "service_terms",
        "https://openai.com/policies/usage-policies/",
        "data_sources/service_terms/openai/openai_usage_policies.md",
        "OpenAI",
    ),
    Source(
        "OpenAI API Data Controls",
        "service_terms",
        "https://developers.openai.com/api/docs/guides/your-data",
        "data_sources/service_terms/openai/openai_api_data_controls.md",
        "OpenAI",
    ),
    Source(
        "Gemini API Additional Terms of Service",
        "service_terms",
        "https://ai.google.dev/gemini-api/terms",
        "data_sources/service_terms/google/gemini_api_terms.md",
        "Google",
    ),
    Source(
        "Gemini API Rate Limits",
        "service_terms",
        "https://ai.google.dev/gemini-api/docs/rate-limits",
        "data_sources/service_terms/google/gemini_api_rate_limits.md",
        "Google",
    ),
    Source(
        "Google Cloud Service Specific Terms",
        "service_terms",
        "https://cloud.google.com/terms/service-terms",
        "data_sources/service_terms/google_cloud/google_cloud_service_terms.md",
        "Google Cloud",
    ),
    Source(
        "Gemini Enterprise Agent Platform and Zero Data Retention",
        "service_terms",
        "https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention",
        "data_sources/service_terms/google_cloud/google_cloud_genai_zdr.md",
        "Google Cloud",
    ),
    Source(
        "Anthropic API and Data Retention",
        "service_terms",
        "https://docs.anthropic.com/en/docs/build-with-claude/zero-data-retention",
        "data_sources/service_terms/anthropic/anthropic_api_data_retention.md",
        "Anthropic",
    ),
    Source(
        "Claude Code Data Usage",
        "service_terms",
        "https://docs.anthropic.com/en/docs/claude-code/data-usage",
        "data_sources/service_terms/anthropic/anthropic_claude_code_data_usage.md",
        "Anthropic",
    ),
    Source(
        "Azure OpenAI Data Privacy and Security",
        "service_terms",
        "https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy",
        "data_sources/service_terms/microsoft/azure_openai_data_privacy.md",
        "Microsoft",
    ),
    Source(
        "Azure OpenAI FAQ",
        "service_terms",
        "https://learn.microsoft.com/en-us/azure/foundry-classic/openai/faq",
        "data_sources/service_terms/microsoft/azure_openai_faq.md",
        "Microsoft",
    ),
]


class MarkdownExtractor(HTMLParser):
    BLOCK_TAGS = {"p", "li", "section", "article", "tr", "blockquote", "pre", "h1", "h2", "h3", "h4"}
    SKIP_TAGS = {"script", "style", "noscript", "svg"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in self.SKIP_TAGS:
            self.skip_depth += 1
            return
        if self.skip_depth:
            return
        if re.fullmatch(r"h[1-6]", tag):
            self.parts.append("\n" + "#" * int(tag[1]) + " ")
        elif tag in self.BLOCK_TAGS:
            self.parts.append("\n")
        elif tag == "br":
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag in self.SKIP_TAGS and self.skip_depth:
            self.skip_depth -= 1
            return
        if not self.skip_depth and (tag in self.BLOCK_TAGS or re.fullmatch(r"h[1-6]", tag)):
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if self.skip_depth:
            return
        text = normalize_space(data)
        if text:
            self.parts.append(text + " ")

    def markdown(self, title: str, source_url: str) -> str:
        body = "".join(self.parts)
        lines = [normalize_space(line) for line in body.splitlines()]
        lines = [line for line in lines if line]
        compact: list[str] = []
        previous = ""
        for line in lines:
            if line != previous:
                compact.append(line)
            previous = line
        return f"# {title}\n\nSource: {source_url}\n\n" + "\n\n".join(compact) + "\n"


def normalize_space(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def is_allowed_domain(url: str) -> bool:
    hostname = urlparse(url).hostname or ""
    return hostname in ALLOWED_DOMAINS


def request_url(url: str) -> tuple[bytes, Message, str]:
    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
        return response.read(), response.headers, response.geturl()


def can_fetch(url: str) -> tuple[bool, str]:
    parsed = urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    parser = robotparser.RobotFileParser()
    parser.set_url(robots_url)
    try:
        data, _, _ = request_url(robots_url)
        parser.parse(data.decode("utf-8", errors="replace").splitlines())
    except Exception as exc:
        return True, f"robots.txt check unavailable: {type(exc).__name__}: {exc}"
    return parser.can_fetch(USER_AGENT, url), ""


def decode_html(data: bytes, headers: Message) -> str:
    charset = headers.get_content_charset()
    if charset:
        return data.decode(charset, errors="replace")
    match = re.search(br"<meta[^>]+charset=['\"]?([A-Za-z0-9._-]+)", data[:4096], re.I)
    if match:
        charset = match.group(1).decode("ascii", errors="ignore")
        return data.decode(charset, errors="replace")
    return data.decode("utf-8", errors="replace")


def file_type_for(url: str, headers: Message, path: Path) -> str:
    content_type = headers.get_content_type().lower()
    suffix = path.suffix.lower().lstrip(".")
    if suffix == "md" or "html" in content_type:
        return "md"
    if suffix:
        return suffix
    if "pdf" in content_type:
        return "pdf"
    return "bin"


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write_csv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def save_source(source: Source, downloaded_at: str) -> tuple[dict[str, str] | None, dict[str, str] | None]:
    try:
        if not is_allowed_domain(source.source_url):
            raise ValueError(f"domain is not in official allowlist: {source.source_url}")

        out_path = ROOT_DIR / source.file_path
        if out_path.exists() and out_path.stat().st_size > 0:
            file_type = out_path.suffix.lower().lstrip(".") or "bin"
            return {
                "title": source.title,
                "category": source.category,
                "source_url": source.source_url,
                "file_path": source.file_path.replace("\\", "/"),
                "organization": source.organization,
                "version": source.version,
                "published_date": source.published_date,
                "downloaded_at": downloaded_at,
                "file_type": "md" if file_type == "md" else file_type,
                "notes": source.notes or "already present; skipped download",
            }, None

        allowed, robots_note = can_fetch(source.source_url)
        if not allowed:
            raise PermissionError("blocked by robots.txt")

        data, headers, final_url = request_url(source.source_url)
        if not is_allowed_domain(final_url):
            raise ValueError(f"redirected outside allowed domains: {final_url}")

        out_path.parent.mkdir(parents=True, exist_ok=True)
        file_type = file_type_for(final_url, headers, out_path)

        if file_type == "md":
            extractor = MarkdownExtractor()
            extractor.feed(decode_html(data, headers))
            out_path.write_text(extractor.markdown(source.title, final_url), encoding="utf-8")
        else:
            out_path.write_bytes(data)

        notes = "; ".join(note for note in [source.notes, robots_note] if note)
        return {
            "title": source.title,
            "category": source.category,
            "source_url": final_url,
            "file_path": source.file_path.replace("\\", "/"),
            "organization": source.organization,
            "version": source.version,
            "published_date": source.published_date,
            "downloaded_at": downloaded_at,
            "file_type": file_type,
            "notes": notes,
        }, None
    except (HTTPError, URLError, TimeoutError, OSError, ValueError, PermissionError) as exc:
        return None, {
            "title": source.title,
            "category": source.category,
            "source_url": source.source_url,
            "organization": source.organization,
            "reason": f"{type(exc).__name__}: {exc}",
        }


def merge_rows(existing: list[dict[str, str]], additions: list[dict[str, str]]) -> list[dict[str, str]]:
    merged: dict[str, dict[str, str]] = {}
    for row in existing + additions:
        key = row.get("file_path") or row.get("source_url") or row.get("title", "")
        merged[key] = row
    return list(merged.values())


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    downloaded_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    existing_metadata = load_csv(METADATA_PATH)
    existing_failed = load_csv(FAILED_PATH)
    metadata_rows: list[dict[str, str]] = []
    failed_rows: list[dict[str, str]] = []

    for index, source in enumerate(SOURCES, start=1):
        print(f"[{index}/{len(SOURCES)}] {source.title}", flush=True)
        metadata, failed = save_source(source, downloaded_at)
        if metadata:
            metadata_rows.append(metadata)
            print(f"  saved: {metadata['file_path']}", flush=True)
        if failed:
            failed_rows.append(failed)
            print(f"  failed: {failed['reason']}", flush=True)
        time.sleep(REQUEST_DELAY_SECONDS)

    write_csv(METADATA_PATH, merge_rows(existing_metadata, metadata_rows), METADATA_FIELDS)
    write_csv(FAILED_PATH, failed_rows or existing_failed, FAILED_FIELDS)

    print(f"\nnew metadata rows: {len(metadata_rows)}", flush=True)
    print(f"new failed rows:   {len(failed_rows)}", flush=True)


if __name__ == "__main__":
    main()
