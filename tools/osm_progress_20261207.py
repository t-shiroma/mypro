import openpyxl, math
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
F='メイリオ'; th=Side(style='thin',color='999999'); BD=Border(left=th,right=th,top=th,bottom=th)
HEAD=PatternFill('solid',fgColor='1F4E79'); NOTE=PatternFill('solid',fgColor='FFF2CC')
ST={'対応済み':'E2EFDA','作成中':'DDEBF7','ご確認待ち':'FCE4D6','検討中':'EDEDED','稼働後':'EDEDED','合意済み':'E2EFDA','保留':'EDEDED'}
wb=openpyxl.Workbook()
def h(ws,r,cols,widths):
    mx=20
    for v,w in zip(cols,widths):
        if v: mx=max(mx,math.ceil(len(str(v))/(w*0.55))*15+6)
    ws.row_dimensions[r].height=mx
def sheet(name,title,lead,headers,widths,rows,status_col=None,memo=True):
    ws=wb.create_sheet(name)
    ws['A1']=title; ws['A1'].font=Font(name=F,size=14,bold=True)
    if lead: ws['A2']=lead; ws['A2'].font=Font(name=F,size=10); ws['A2'].alignment=Alignment(wrap_text=True); ws.merge_cells(start_row=2,start_column=1,end_row=2,end_column=len(headers)+(1 if memo else 0)); ws.row_dimensions[2].height=36
    hs=headers+(['打合せメモ'] if memo else []); ws_=widths+([30] if memo else [])
    for i,(t,w) in enumerate(zip(hs,ws_),1):
        c=ws.cell(4,i,t); c.font=Font(name=F,size=10,bold=True,color='FFFFFF'); c.fill=HEAD; c.border=BD; c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
        ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width=w
    for j,row in enumerate(rows,5):
        for i,v in enumerate(list(row)+([''] if memo else []),1):
            c=ws.cell(j,i,v); c.font=Font(name=F,size=10); c.border=BD; c.alignment=Alignment(wrap_text=True,vertical='top')
            if memo and i==len(hs): c.fill=NOTE
            if status_col and i==status_col and v in ST: c.fill=PatternFill('solid',fgColor=ST[v]); c.alignment=Alignment(horizontal='center',vertical='top',wrap_text=True)
        h(ws,j,row,widths)
    ws.page_setup.orientation='landscape'; ws.page_setup.paperSize=9; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
    return ws
# 表紙
s=wb.active; s.title='表紙・サマリ'
s['A1']='OkinawaStayManager 進捗報告'; s['A1'].font=Font(name=F,size=16,bold=True)
s['A2']='報告日:2026年12月7日 / 作成:株式会社リュウズシステム / 対象:12月1日の打合せ(テスト結果チェックシート 2026-11-28・31件)以降の対応'; s['A2'].font=Font(name=F,size=10)
s.column_dimensions['A'].width=26; s.column_dimensions['B'].width=12; s.column_dimensions['C'].width=80
rows=[('区分','件数・状況','内容'),
('対応済み(開発環境で確認可)','24件','計算・表示・入力チェック 9件、画面の統一・改善 12件(郵便番号から住所の入力を含む)、申告書の宛先の那覇県税事務所への一本化(No.7)、所在地の付記の削除(No.10)、ダッシュボードの宿泊の実績(No.6 第1段)'),
('作成中','2件','納付書の出力(No.9):県の宿泊税計算ツールの納付書と同じ3枚続きの様式で出力/Airbnb 取り込みの「準備中」表記(No.15)'),
('ご確認・ご回答のお願い','4件','開発環境での再確認(3件)、No.14 テストに使った施設の種別、No.16 支払総額入力のご検討結果'),
('今後の予定','—','12月中:納付書の出力・本番環境での最終確認/1月中旬:本番環境の公開準備・お支払い(カード決済)の本番切り替え/2027年2月1日:宿泊税の施行・稼働')]
for j,row in enumerate(rows,4):
    for i,v in enumerate(row,1):
        c=s.cell(j,i,v); c.font=Font(name=F,size=10,bold=(j==4),color='FFFFFF' if j==4 else None); c.border=BD; c.alignment=Alignment(wrap_text=True,vertical='top')
        if j==4: c.fill=HEAD
    s.row_dimensions[j].height=max(20,math.ceil(len(row[2])/(80*0.55))*15+6)
s.page_setup.orientation='landscape'; s.page_setup.paperSize=9; s.sheet_properties.pageSetUpPr.fitToPage=True; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0
H=['No.','ご指摘・議題','12/1 の結論','対応・結果','状況']; W=[7,30,22,58,11]
sheet('確認事項の結果','制度・運用の確認事項の結果','12月1日の打合せで当社あずかりとした確認の結果です。',H,W,[
('7','申告書の提出先は那覇県税事務所長宛てではないか','当社で確認','県の「宿泊税特別徴収事務の手引き(令和8年10月版)」22ページで、申告書・月計表は那覇県税事務所に提出すると確認しました。申告書の宛先を「那覇県税事務所長 殿」に一本化しました(市町村宿泊税を課す石垣市・名護市・宮古島市・本部町・恩納村・北谷町の施設は、従来どおり市町村経由)','対応済み'),
('10','申告書(控)の所在地の後ろの「(沖縄市)」は必要か','削除する方向','所在地の後ろの市町村の付記を外しました','対応済み'),
('9','銀行で支払う納付書の印刷','県のフォームを参照して追加','県の宿泊税計算ツールの「納付書」シート(領収証書・納入書原符・領収済通知書の3枚続き、A4横)と同じ形で、申告の画面から出力できるようにします。施設番号・納入者・実績年月と税額(特例の3か月分まで)・納期限を自動で入れます','作成中'),
('8','電子申告のデータも取り込んでほしい','電子申請の調査','手引きの3章で、宿泊税は eLTAX(PCdeskNext)で電子申告・電子納付ができると確認しました。データの取り込みの形式は、県の「eLTAX の手引き」が準備中のため、公開後に確認し、稼働後の対応として検討します','検討中'),
('14','職業の記入は必須か','旅館・ホテル業で再チェック','旅館業法の改正(令和5年12月13日施行)で、宿泊者名簿の記載事項から「職業」は削除されています。本システムでも旅館・ホテル営業と簡易宿所営業では職業を任意にしています。住宅宿泊事業(民泊)は住宅宿泊事業法で職業が記載事項のため必須です。テストで職業が必須になった施設の営業種別を教えてください','ご確認待ち'),
('12・13','旅券の写しの扱い','現状の運用で OK','現在の作り(紙の写しを施設で保管/画像で保存〔暗号化〕を選ぶ)のままとします','合意済み'),
('28','宿泊実績を入れてから名簿を入れる流れ','予約からの流れ','予約(予約サイト・サイトコントローラー)のデータを宿泊実績として取り込む方向で、稼働後に検討します','検討中'),
])
sheet('機能追加・その他','機能追加・その他の状況','',H,W,[
('6','ダッシュボードに収入総額・宿泊日数・稼働率・グラフ、年月の比較','対応します','第1段として、収入総額・宿泊件数・延べ泊数・延べ宿泊者数・宿泊税額と、前月比・前年同月比、12か月の推移グラフを追加しました(開発環境で確認可)。稼働率は施設の部屋数の登録が必要なため、第2段として稼働後に対応します','対応済み'),
('16','支払総額で入力したい','再検討(御社)','ご検討の結果(宿泊税を含む総額か、含まない総額か)をいただき次第、1月中の対応を予定しています','ご確認待ち'),
('15','Airbnb 取り込みは工事中表記がよい','メモ「2月から提供開始?」','Airbnb 側の明細の形式が2027年2月以降にしか確定せず検証ができないため、「準備中」の表記にし、利用者は取り込みを使えないようにします(2月以降に形式を確認して提供)','作成中'),
('20','予約経路・受領額は必要か','一旦保留・そのまま','現状のまま(説明文を表示)としています','保留'),
('Q2','課税区分を変えたときの計算し直し','画面で計算し直す運用で OK','現在の作りのままとします','合意済み'),
('2','郵便番号からの住所の入力','—','日本郵便の郵便番号データ(2026年11月24日版)を入れ、特別徴収義務者・施設の画面で使えるようになりました。データは当社で毎月更新します','対応済み'),
])
sheet('お願い・今後の予定','お願い・今後の予定','',['区分','内容','時期'],[16,80,20],[
('お願い','開発環境で、月計表の金額・計算書の表示・入力の警告と、画面の改善(12件)の再確認','12月中旬まで'),
('お願い','氏名・住所・電話の欄に自動入力が入らないかの再確認(お使いのパソコン)','12月中旬まで'),
('お願い','No.31 の原因の確定のため、画面サンプル2を作ったときの入力の順番','12月中旬まで'),
('お願い','No.14(施設の営業種別)・No.16(支払総額のご検討結果)のご回答','12月中旬まで'),
('当社','納付書の出力(No.9)を開発環境に反映し、ご連絡','12月中'),
('当社','本番環境での最終確認・公開準備、お支払い(カード決済)の本番切り替え','2027年1月中旬'),
('当社','eLTAX のデータ取り込み(No.8)の調査(県の手引きの公開後)','稼働後'),
('当社','ダッシュボード第2段(稼働率)(No.6)','稼働後'),
('全体','宿泊税の施行・稼働','2027年2月1日'),
('全体','次回の打合せの日程','[未定]'),
])
wb.save('/home/user/mypro/deliverables/OSM_進捗報告_20261207.xlsx')
