# blue-shield 検証環境のテスト用アカウント ヒアリングシート(振興基金向け・Excel)
# 組織区分・権限は blue-shield docs/設計書/02_基本設計書.md §5、漁協は apps/api/src/db/seed/data/business_operators.json
import json
import math
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = "deliverables/blue-shield_テスト用アカウント_ヒアリングシート_20261208.xlsx"
OPERATORS = json.load(open("/home/user/blue-shield/apps/api/src/db/seed/data/business_operators.json", encoding="utf-8"))
F = "メイリオ"
HEAD = PatternFill("solid", fgColor="1F3864")
YELLOW = PatternFill("solid", fgColor="FFF2CC")
GRAY = PatternFill("solid", fgColor="EDEDED")
thin = Side(style="thin", color="999999")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")

wb = Workbook()


def h(texts_widths):
    n = 1
    for t, w in texts_widths:
        lines = sum(max(1, math.ceil(len(p) / (w * 0.53))) for p in str(t or "").split("\n"))
        n = max(n, lines)
    return n * 15 + 6


def page(ws, landscape=True):
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True


def head(ws, title, lead, widths, header_row=4):
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws["A1"] = title
    ws["A1"].font = Font(name=F, size=14, bold=True)
    ws["A2"] = lead
    ws["A2"].font = Font(name=F, size=10)
    ws["A2"].alignment = WRAP
    ws.merge_cells(f"A2:{list(widths)[-1]}2")
    ws.row_dimensions[2].height = h([(lead, sum(widths.values()))])
    page(ws)
    ws.print_title_rows = f"{header_row}:{header_row}"
    ws.freeze_panes = f"A{header_row + 1}"


def table(ws, headers, rows, widths, yellow=(), start=4, gray_rows=(), empty_rows=0):
    cols = list(widths)
    for i, t in enumerate(headers):
        c = ws.cell(row=start, column=i + 1, value=t)
        c.font = Font(name=F, size=10, bold=True, color="FFFFFF")
        c.fill = HEAD
        c.border = BORDER
        c.alignment = Alignment(wrap_text=True, vertical="center")
    ws.row_dimensions[start].height = h([(t, widths[cols[i]]) for i, t in enumerate(headers)])
    all_rows = list(rows) + [[""] * len(headers) for _ in range(empty_rows)]
    for r, row in enumerate(all_rows, start=start + 1):
        for i, v in enumerate(row):
            c = ws.cell(row=r, column=i + 1, value=v)
            c.font = Font(name=F, size=10, color="595959" if (r - start - 1) in gray_rows else "000000")
            c.alignment = WRAP
            c.border = BORDER
            if (r - start - 1) in gray_rows:
                c.fill = GRAY
            elif i in yellow:
                c.fill = YELLOW
        ws.row_dimensions[r].height = max(22, h([(v, widths[cols[i]]) for i, v in enumerate(row)]))
    return start + 1, start + len(all_rows)


# ---------------- はじめに ----------------
ws = wb.active
ws.title = "はじめに"
ws.column_dimensions["A"].width = 3
ws.column_dimensions["B"].width = 100
lines = [
    ("検証環境のテスト用アカウントについてのお伺い", Font(name=F, size=16, bold=True)),
    ("2026年12月8日　株式会社リュウズシステム", None),
    (None, None),
    ("沖縄県漁業振興基金　ご担当者様", Font(name=F, size=11)),
    (None, None),
    ("いつもお世話になっております。外国漁船操業等調査・監視事業システムの検証環境で、振興基金の皆様にテストしていただくためのアカウントを準備いたします。", None),
    ("お手数ですが、このファイルの黄色の欄にご記入のうえ、ご返送ください。いただいた内容をもとに、当社でアカウントと端末証明書を作成し、ログイン ID・初期パスワードを別途お知らせします。", None),
    (None, None),
    ("ご記入いただくシート", Font(name=F, size=11, bold=True)),
    ("1. アカウント一覧:テストに使うアカウント(1 行 1 アカウント)", None),
    ("2. 端末・接続環境:テストに使うパソコンと、インターネットの接続環境", None),
    ("3. ご確認事項:テストの期間・進め方についてのご質問", None),
    ("参考_組織区分と権限、参考_漁協一覧 はご記入不要です(アカウント一覧の選択肢の説明です)。", None),
    (None, None),
    ("アカウントについて", Font(name=F, size=11, bold=True)),
    ("・アカウントには「組織区分」(基金・漁協・水産庁・沖縄県)があり、区分によって使える画面と見られるデータが変わります(「参考_組織区分と権限」シート)。漁協のアカウントは、自分の漁協のデータだけを見る・登録できます。", None),
    ("・漁協の立場での入力や、水産庁・沖縄県の立場での閲覧もテストしていただけるよう、振興基金の方が漁協・水産庁・沖縄県のアカウントを使うこともできます(例:基金の職員が「今帰仁漁協」のアカウントで速報を入力してみる)。", None),
    ("・1 人で複数のアカウント(例:基金用と漁協用)をお使いいただいても構いません。同じパソコン・ブラウザで切り替える場合は、いったんログアウトしてから別のアカウントでログインしてください。", None),
    (None, None),
    ("検証環境のセキュリティについて", Font(name=F, size=11, bold=True)),
    ("本番と同じ仕組みで確認していただくため、検証環境にも次の仕組みがあります。", None),
    ("・端末証明書:登録したパソコンからだけ接続できます。テストに使うパソコンごとに証明書(ファイル)をお渡しし、パソコンに取り込んでいただきます(手順書をお付けします)。", None),
    ("・2段階認証:ログインのとき、パスワードに加えて、スマートフォンの認証アプリ(Google Authenticator・Microsoft Authenticator など)に表示される 6 桁の番号を入力します。アカウントごとに「必須」か「任意」を設定できます。", None),
    ("・IP アドレスの制限(任意):事務所の固定の IP アドレスからだけ接続できるようにする仕組みです。テストで使うかどうかを「端末・接続環境」シートでお知らせください。", None),
    ("・本システムはパソコン専用です。スマートフォン・タブレットからは操作できません(認証アプリを使うのは問題ありません)。", None),
    (None, None),
    ("ご記入のしかた・お願い", Font(name=F, size=11, bold=True)),
    ("・灰色の行は記入例です。黄色の欄にご記入ください(選択肢のある欄は、セルを選ぶと一覧から選べます)。分からない欄は空欄のままで構いません。", None),
    ("・パスワードはこのシートに書かないでください。初期パスワードは当社からお知らせし、初めてのログインのあとに変更していただきます。", None),
    ("・検証環境のデータは、当社が作成した架空のテストデータです。実際の船名・個人情報などは登録しないでください。", None),
]
for i, (t, f) in enumerate(lines, start=1):
    if t is None:
        continue
    c = ws.cell(row=i, column=2, value=t)
    c.font = f or Font(name=F, size=10)
    c.alignment = Alignment(wrap_text=True, vertical="top")
    if i > 2:
        ws.row_dimensions[i].height = h([(t, 100)])
page(ws, landscape=False)

# ---------------- 参考_漁協一覧(選択肢の元) ----------------
wl = wb.create_sheet("参考_漁協一覧")
wl.column_dimensions["A"].width = 6
wl.column_dimensions["B"].width = 36
wl["A1"] = "参考_漁協一覧"
wl["A1"].font = Font(name=F, size=14, bold=True)
wl["A2"] = "漁協のアカウントで選べる事業実施者です(ご記入不要)。"
wl["A2"].font = Font(name=F, size=10)
table(wl, ["No", "事業実施者"], [(i + 1, o["name"]) for i, o in enumerate(OPERATORS)], {"A": 6, "B": 36})
op_first, op_last = 5, 4 + len(OPERATORS)
page(wl, landscape=False)

# ---------------- アカウント一覧 ----------------
ws = wb.create_sheet("アカウント一覧", 1)
w = {"A": 5, "B": 12, "C": 26, "D": 16, "E": 20, "F": 28, "G": 12, "H": 30, "I": 24}
head(ws, "1. アカウント一覧",
     "テストに使うアカウントを 1 行に 1 つご記入ください。灰色の行は記入例です。「組織区分」が漁協の場合は「漁協名」もお選びください。ログイン ID は当社で決めてお知らせします(ご希望があれば「備考」へ)。メールアドレスは、ログイン ID・初期パスワードのご連絡と、テストのお問い合わせにだけ使います。",
     w)
examples = [
    ("例1", "基金", "", "沖縄 太郎", "事業課 主任", "taro@example.jp", "必須", "基金として、全体の確認・承認・帳票の確認", ""),
    ("例2", "漁協", "今帰仁漁業協同組合", "沖縄 太郎", "事業課 主任", "taro@example.jp", "任意", "漁協の立場で、事前連絡・定時連絡・速報の入力", "例1と同じ人が使う"),
    ("例3", "水産庁", "", "沖縄 花子", "事業課", "hanako@example.jp", "任意", "水産庁の立場での閲覧の確認", ""),
]
rows = examples + [(i, "", "", "", "", "", "", "", "") for i in range(1, 16)]
first, last = table(ws, ["No", "組織区分", "漁協名\n(漁協の場合)", "お使いになる方の氏名", "部署・役職", "メールアドレス(連絡用)", "2段階認証", "このアカウントで主にテストすること", "備考"],
                    rows, w, yellow=(1, 2, 3, 4, 5, 6, 7, 8), gray_rows=(0, 1, 2))
dv1 = DataValidation(type="list", formula1='"基金,漁協,水産庁,沖縄県"', allow_blank=True)
dv2 = DataValidation(type="list", formula1=f"=参考_漁協一覧!$B${op_first}:$B${op_last}", allow_blank=True)
dv3 = DataValidation(type="list", formula1='"必須,任意"', allow_blank=True)
for dv, col in ((dv1, "B"), (dv2, "C"), (dv3, "G")):
    ws.add_data_validation(dv)
    dv.add(f"{col}{first + 3}:{col}{last}")
ws.row_dimensions[last + 2].height = 40
ws.cell(row=last + 2, column=1, value="※2段階認証の「必須」は、ログインのたびに認証アプリの番号が必要です。「任意」は、ご本人が設定した場合だけ番号が必要になります。本番では基金のアカウントは「必須」をおすすめしています。").font = Font(name=F, size=9)
ws.cell(row=last + 2, column=1).alignment = WRAP
ws.merge_cells(start_row=last + 2, start_column=1, end_row=last + 2, end_column=9)

# ---------------- 端末・接続環境 ----------------
ws = wb.create_sheet("端末・接続環境", 2)
w = {"A": 5, "B": 22, "C": 18, "D": 20, "E": 18, "F": 22, "G": 30}
head(ws, "2. 端末・接続環境",
     "テストに使うパソコンを 1 台 1 行でご記入ください。パソコンごとに端末証明書をお渡しします。証明書の取り込みは、パソコンの管理者の権限が要らない手順です(会社の設定で取り込めない場合があるため、「情報システムの担当」をお知らせください)。",
     w)
rows = [("例", "基金 事務局 PC-01", "事務局", "沖縄 太郎", "Windows 11", "Microsoft Edge", "")] + [(i, "", "", "", "", "", "") for i in range(1, 11)]
first, last = table(ws, ["No", "端末名(呼び方)", "設置場所", "主にお使いになる方", "OS", "ブラウザ", "備考"], rows, w,
                    yellow=(1, 2, 3, 4, 5, 6), gray_rows=(0,))
dv_os = DataValidation(type="list", formula1='"Windows 11,Windows 10,Mac,その他"', allow_blank=True)
dv_br = DataValidation(type="list", formula1='"Microsoft Edge,Google Chrome,その他"', allow_blank=True)
for dv, col in ((dv_os, "E"), (dv_br, "F")):
    ws.add_data_validation(dv)
    dv.add(f"{col}{first + 1}:{col}{last}")

ws._print_rows = None
r0 = last + 2
from openpyxl.worksheet.pagebreak import Break
ws.row_breaks.append(Break(id=r0 - 1))
ws.cell(row=r0, column=1, value="接続環境").font = Font(name=F, size=11, bold=True)
w2 = {"A": 5, "B": 22, "C": 56, "D": 0}
q = [
    ("1", "事務所の IP アドレス", "インターネットに出るときの IP アドレスが決まっている(固定の IP アドレス)場合は、その番号をご記入ください。分からない場合は「不明」で構いません(情報システムの担当の方・回線の契約でお分かりになります)。"),
    ("2", "IP アドレスの制限", "テストで IP アドレスの制限を使いますか。使う場合は、登録した IP アドレス以外(ご自宅・外出先など)からは基金のアカウントでログインできなくなります。(使う/使わない/本番だけ使う)"),
    ("3", "情報システムの担当", "パソコンへの証明書の取り込みや、通信の制限(プロキシ・フィルタリング)についてお問い合わせできる方・会社がいらっしゃればお知らせください。"),
    ("4", "認証アプリ", "2段階認証に使うスマートフォンの認証アプリを入れられますか(会社の決まりで入れられない場合はお知らせください)。"),
]
hr = r0 + 1
for i, t in enumerate(["No", "項目", "ご確認したいこと"]):
    c = ws.cell(row=hr, column=i + 1, value=t)
    c.font = Font(name=F, size=10, bold=True, color="FFFFFF")
    c.fill = HEAD
    c.border = BORDER
ws.merge_cells(start_row=hr, start_column=3, end_row=hr, end_column=4)
c = ws.cell(row=hr, column=5, value="ご回答")
c.font = Font(name=F, size=10, bold=True, color="FFFFFF")
c.fill = HEAD
c.border = BORDER
ws.merge_cells(start_row=hr, start_column=5, end_row=hr, end_column=7)
for k, (no, item, text) in enumerate(q, start=hr + 1):
    for col, v in ((1, no), (2, item), (3, text)):
        c = ws.cell(row=k, column=col, value=v)
        c.font = Font(name=F, size=10)
        c.alignment = WRAP
        c.border = BORDER
    ws.merge_cells(start_row=k, start_column=3, end_row=k, end_column=4)
    for col in range(5, 8):
        ws.cell(row=k, column=col).fill = YELLOW
        ws.cell(row=k, column=col).border = BORDER
    ws.merge_cells(start_row=k, start_column=5, end_row=k, end_column=7)
    ws.row_dimensions[k].height = h([(text, 38)])
dv_ip = DataValidation(type="list", formula1='"使う,使わない,本番だけ使う"', allow_blank=True)
ws.add_data_validation(dv_ip)
dv_ip.add(f"E{hr + 2}")
ws.cell(row=hr + 2, column=5).alignment = WRAP

# ---------------- ご確認事項 ----------------
ws = wb.create_sheet("ご確認事項", 3)
w = {"A": 5, "B": 24, "C": 70, "D": 40}
head(ws, "3. ご確認事項", "テストの期間・進め方についてお伺いします。黄色の欄にご記入ください。", w)
rows = [
    ("1", "テストの期間", "テストを始めたい日と、終える予定の日をお知らせください(アカウントと証明書はその前日までにお渡しします)。", ""),
    ("2", "漁協の方の参加", "漁協の職員の方にもテストに参加していただく予定はありますか。ある場合は、その漁協と人数をお知らせください(漁協の方のアカウント・端末証明書も同じように準備します。このシートの「アカウント一覧」「端末・接続環境」に続けてご記入いただいても構いません)。", ""),
    ("3", "水産庁・沖縄県のアカウント", "水産庁・沖縄県の方ご本人にもテストしていただきますか。それとも、振興基金の方が水産庁・沖縄県の立場の画面を確認されますか。", ""),
    ("4", "ログイン ID・初期パスワードのお知らせ方法", "当社からのお知らせ方法のご希望をお知らせください(例:ログイン ID はメール、初期パスワードは別のメールまたは電話)。", ""),
    ("5", "テストで確認したい業務", "特に重点的に確認したい業務・帳票があればお知らせください(例:毎月の報告書兼請求書の作成と一括印刷、年度の切り替え)。テストの進め方の資料に反映します。", ""),
    ("6", "テスト終了後のアカウント", "テストに使ったアカウントは、本番では使わず、本番用に改めて作成する予定です(検証環境のデータは本番に移しません)。この進め方でよろしいでしょうか。", ""),
    ("7", "テスト中のお問い合わせ先", "テスト中のご質問・不具合のご連絡を取りまとめていただく方(窓口の方)をお知らせください。", ""),
]
table(ws, ["No", "項目", "ご確認したいこと", "ご回答"], rows, w, yellow=(3,))

# ---------------- 参考_組織区分と権限 ----------------
ws = wb.create_sheet("参考_組織区分と権限", 4)
w = {"A": 34, "B": 14, "C": 18, "D": 14, "E": 14}
head(ws, "参考_組織区分と権限",
     "組織区分ごとに使える機能です(ご記入不要)。◎＝全漁協のデータを登録・修正・出力、○＝自分の漁協のデータだけ登録・修正・出力、◇＝自分の漁協のデータだけ見る・出力、△＝全漁協のデータを見る・出力(修正はできません)、×＝使えません(メニューに出ません)。",
     w)
rows = [
    ("ポータル(ホーム)", "◎", "○", "△", "△"),
    ("参加船名簿の登録", "◎", "○", "△", "△"),
    ("参加船名簿の一括承認", "◎", "×", "×", "×"),
    ("計画日数の登録", "◎", "○", "×", "×"),
    ("事前連絡の登録・変更・中止", "◎", "○", "△", "△"),
    ("定時連絡の登録", "◎", "○", "△", "△"),
    ("定時連絡の検索・出力・一括出力", "◎", "◇", "△", "△"),
    ("速報の登録", "◎", "○", "△", "△"),
    ("速報の検索・出力・一括出力", "◎", "◇", "△", "△"),
    ("燃料費一覧・助成金支払日の登録", "◎", "○(支払予定日のみ)", "×", "×"),
    ("報告書兼請求書・助成金領収書・台紙", "◎", "○", "×", "×"),
    ("統括表・明細表", "◎", "○", "×", "×"),
    ("漁場情報の登録", "◎", "○", "△", "△"),
    ("実績報告書①・②", "◎", "○", "△", "△"),
    ("実績報告書③・調査船出動計画表", "◎", "○", "×", "×"),
    ("海域図", "◎", "◇", "△", "△"),
    ("各種機器管理", "◎", "◇", "×", "×"),
    ("年次更新・ユーザー管理・マスタ管理・お知らせ・操作ログ", "◎", "×", "×", "×"),
    ("IP アドレスの制限・端末証明書の管理", "◎", "×", "×", "×"),
    ("2段階認証(ご本人の設定)", "○", "○", "○", "○"),
]
table(ws, ["機能", "基金", "漁協", "水産庁", "沖縄県"], rows, w)
for r in range(5, 5 + len(rows)):
    for col in range(2, 6):
        ws.cell(row=r, column=col).alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)

wb.move_sheet("参考_漁協一覧", offset=len(wb.sheetnames))
wb.active = 0
wb.save(OUT)
print(OUT)
