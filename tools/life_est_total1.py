import openpyxl, math
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
F='メイリオ'; th=Side(style='thin',color='999999'); BD=Border(left=th,right=th,top=th,bottom=th)
HEAD=PatternFill('solid',fgColor='1F4E79'); SUB=PatternFill('solid',fgColor='DDEBF7'); IN=PatternFill('solid',fgColor='FFF2CC')
def c(ws,r,col,v,bold=False,fill=None,color=None,align=None,size=10,border=True,fmt=None):
    x=ws.cell(r,col,v); x.font=Font(name=F,size=size,bold=bold,color=color)
    x.alignment=Alignment(wrap_text=True,vertical='center' if align else 'top',horizontal=align)
    if border: x.border=BD
    if fill: x.fill=fill
    if fmt: x.number_format=fmt
    return x
def h(ws,r,text,width): ws.row_dimensions[r].height=max(20,math.ceil(len(text)/(width*0.52))*15+6)
wb=openpyxl.Workbook(); s=wb.active; s.title='お見積り'
for col,w in zip('ABCDEFGH',[5,28,11,11,10,9,9,52]): s.column_dimensions[col].width=w
s.merge_cells('A1:H1'); c(s,1,1,'お見積り(J-Rent 移行:5マスタ+入居中の賃貸契約)',True,size=16,border=False)
c(s,3,1,'ライフコーポレーション 御中',True,size=12,border=False); s.merge_cells('A3:E3')
for i,(k,v) in enumerate([('見積日','2026年12月3日'),('見積番号','[見積番号]'),('有効期限','[有効期限]'),('','株式会社リュウズシステム')]):
    c(s,3+i,7,k,border=False); c(s,3+i,8,v,bold=(k==''),border=False)
s.merge_cells('A5:F6'); c(s,5,1,'J-Rent へのデータ移行のうち、5マスタ(業者・オーナー・顧客・物件・部屋)と入居中の賃貸契約(賃貸契約情報・契約料金・敷金管理・入居者情報・振替個別設定)の移行作業について、下記のとおりお見積りいたします。',border=False)
r=8
for i,t in enumerate(['No','工程','うち5マスタ','うち賃貸契約','標準','下限','上限','主な作業'],1): c(s,r,i,t,True,HEAD,'FFFFFF','center')
# (工程, 5マスタ std, 賃貸契約 std, low, high, desc)
items=[
 ('仕様確定',7.0,5.0,8.5,17.0,'J-Rent・業務部門様への確認事項の調整、移行データ定義と現行データの対応づけ、コード変換表(組織・エリア・用途・処理区分 等)の確定、仕様書の更新'),
 ('移行プログラムの作成・修正',3.5,7.0,7.0,15.0,'5マスタ:確定した仕様の反映(作成済みのプログラムの修正)。賃貸契約:5ファイルの CSV 作成(賃貸契約情報は J-Rent の契約履歴・契約計上・契約者情報に展開)'),
 ('本番データでの検証',6.5,5.0,8.0,17.75,'本番環境での事前確認と試行実行、エラー一覧の分析と補正方針、ファイルごとのサンプル突合'),
 ('全体の検証・照合',0,2.0,1.5,3.0,'件数・金額(賃料・共益費・敷金)の照合、マスタと契約のひも付けの確認'),
 ('J-Rent 側の取込テスト対応',2.0,1.5,2.0,7.0,'取込エラーの調査・修正(各1回分)'),
 ('リハーサル',3.0,0,2.0,4.0,'移行手順書の作成、リハーサル2回(実行・検証)。賃貸契約も同時に実施'),
 ('本番移行',1.0,0,1.0,1.5,'当日の実行・検証・報告'),
 ('管理',3.5,3.0,4.5,9.5,'打合せ・進捗報告・課題管理'),
]
r+=1; first=r
for i,(a,m,k,lo,hi,d) in enumerate(items,1):
    c(s,r,1,i,align='center'); c(s,r,2,a)
    c(s,r,3,m,align='right',fmt='0.0#'); c(s,r,4,k,align='right',fmt='0.0#')
    c(s,r,5,f'=C{r}+D{r}',align='right',fmt='0.0#'); c(s,r,6,lo,align='right',fmt='0.0#'); c(s,r,7,hi,align='right',fmt='0.0#')
    c(s,r,8,d); h(s,r,d,52); r+=1
c(s,r,1,''); c(s,r,2,'合計(人日)',True,SUB)
for col,L in zip(range(3,8),'CDEFG'): c(s,r,col,f'=SUM({L}{first}:{L}{r-1})',True,SUB,align='right',fmt='0.0#')
c(s,r,8,'',fill=SUB); tot=r; r+=2
c(s,r,2,'単価(円/人日)',True); c(s,r,3,None,fill=IN,align='right',fmt='#,##0'); s.merge_cells(start_row=r,start_column=4,end_row=r,end_column=8); c(s,r,4,'← 単価を入れると金額が計算されます(税抜)',border=False); pr=r; r+=1
c(s,r,2,'金額(税抜・標準)',True,SUB); c(s,r,3,f'=IF(C{pr}="","",E{tot}*C{pr})',True,SUB,align='right',fmt='#,##0')
s.merge_cells(start_row=r,start_column=4,end_row=r,end_column=8); c(s,r,4,f'=IF(C{pr}="","","幅: "&TEXT(F{tot}*C{pr},"#,##0")&" 〜 "&TEXT(G{tot}*C{pr},"#,##0")&" 円")',border=False); r+=2
notes=['・「うち5マスタ」は、既にご提示した5マスタのお見積り(26.5人日)と同じ内容です。「うち賃貸契約」は、移行データ定義(2026年12月受領版)に基づく追加分(23.5人日)です。',
'・5マスタの移行仕様書・移行プログラム・検証環境は作成済みのため、上の工数には含めていません。',
'・幅が出る主な要因は、本番データのエラー件数、J-Rent 側の取込テストの回数、「調整中」の定義(物件・部屋マスタ)の確定内容です。本番データでの試行の結果を見て、必要に応じてお見積りを見直します。',
'・業務部門様側の作業(確認事項へのご回答、エラーデータの修正)は含みません。目安は 8〜13人日です。']
for t in notes:
    s.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8); c(s,r,1,t,border=False); h(s,r,t,130); r+=1
# 対象
t=wb.create_sheet('対象のデータ')
for col,w in zip('ABCDE',[34,10,10,12,50]): t.column_dimensions[col].width=w
for i,x in enumerate(['移行データ定義(ファイル)','項目数','必須','コード項目','区分'],1): c(t,1,i,x,True,HEAD,'FFFFFF','center')
import csv
j=2
for folder,name,n,req,code in csv.reader(open('/home/user/mypro/tools/life_layout_summary.tsv',encoding='utf-8'),delimiter='\t'):
    if folder[3:] not in ('基本情報','賃貸契約','引落'): continue
    for i,v in enumerate([name[:5]+' '+name[6:],int(n),int(req),int(code),'5マスタ' if folder[3:]=='基本情報' else '入居中の賃貸契約'],1): c(t,j,i,v,align='right' if i in (2,3,4) else None)
    j+=1
# 前提
p=wb.create_sheet('前提・確認事項')
p.column_dimensions['A'].width=14; p.column_dimensions['B'].width=100
rows=[('前提','J-Rent の移行データ定義書に沿って、現行システムのデータから CSV を作成します。賃貸契約は、移行時点で入居中の契約が対象です。'),
('前提','コード変換表は、J-Rent のコード一覧のご提供を前提に当社で作成します。'),
('前提','データの誤り(住所・カナ・口座 等)の修正は業務部門様で行っていただきます(当社はエラー一覧を作成します)。'),
('前提','リハーサル(2回)と本番移行は、5マスタと賃貸契約を同時に実施します。'),
('含まない','管理契約・募集の定義(物件契約情報・管理料パターン・物件科目・部屋設備・部屋料金 等)、退去済み・解約済みの契約、請求・入金・滞納の履歴、画像・添付ファイル、J-Rent 側の作業費用'),
('ご確認','契約料金・敷金は、どの月の時点の金額・残高を移行するか(移行の基準日)'),
('ご確認','口座振替・オーナー送金の金融機関・支店コード、ゆうちょ銀行の口座の扱い'),
('ご確認','物件マスタ・部屋マスタの「調整中」の定義の確定時期'),
('ご確認','管理契約・募集のデータを J-Rent に移行しない場合、J-Rent 側での登録方法(手入力 等)'),
('ご確認','5マスタについて先にお送りした確認事項(30件)へのご回答')]
for i,x in enumerate(['区分','内容'],1): c(p,1,i,x,True,HEAD,'FFFFFF','center')
for j,(a,b) in enumerate(rows,2): c(p,j,1,a); c(p,j,2,b); h(p,j,b,100)
for ws in wb:
    ws.page_setup.orientation='landscape'; ws.page_setup.paperSize=9; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
wb.save('/home/user/mypro/deliverables/ライフ_JRent移行_お見積り_5マスタ+案1_20261203.xlsx')
