import openpyxl, csv, math
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
F='メイリオ'; thin=Side(style='thin',color='999999'); B=Border(left=thin,right=thin,top=thin,bottom=thin)
HEAD=PatternFill('solid',fgColor='1F4E79'); SUB=PatternFill('solid',fgColor='DDEBF7'); NOTE=PatternFill('solid',fgColor='FFF2CC')
rows=[l.rstrip('\n').split('\t') for l in open('/home/user/mypro/tools/life_layout_summary.tsv',encoding='utf-8')]
# effort: (std, low, high, group, note)
E={
'01_13_業者マスタ':(0,0,0,'D','見積済み(5マスタ)。項目数の変更なし'),
'02_01_オーナーマスタ':(0,0,0,'D','見積済み(5マスタ)。項目数の変更なし'),
'02_02_顧客マスタ':(0,0,0.25,'D','見積済み。項目 93→95(2項目追加)の反映'),
'03_01_物件マスタ_調整中':(0.5,0.25,0.75,'D','見積済み。項目 120→123・「調整中」の版'),
'04_01_部屋マスタ_調整中':(0.5,0.25,0.75,'D','見積済み。項目 100→103・「調整中」の版'),
'03_04_物件鍵マスタ':(0.25,0,0.5,'C','現行に対応する表が無い可能性(要確認)'),
'03_05_物件登記簿マスタ':(0.25,0.25,0.5,'C','現行 M_BUKKEN_TOUKI'),
'03_06_物件路線ファイル':(0.5,0.25,1,'C','現行に路線の表が無い可能性(要確認)'),
'03_07_入居時連絡先マスタ':(0.25,0.25,0.5,'C',''),
'03_08_ゴミ出しマスタ':(0.5,0.25,0.75,'C','現行 M_BUKKEN_GOMI'),
'03_09_物件周辺施設マスタ':(0.25,0.25,0.5,'C','現行に対応する表が無い可能性(要確認)'),
'03_10_物件付帯駐車場マスタ':(0.5,0.25,0.5,'C','現行 M_HEYA_CHUSHAJO_HAICHI 等'),
'04_04_部屋設備マスタ':(0.5,0.25,0.75,'C','現行 M_HEYA_SETSUBI・C_SETSUBI(設備コードの対応表が要る)'),
'04_05_部屋料金ファイル':(1,0.75,1.5,'C','募集時の賃料・共益費など(金額の確認あり)'),
'04_07_募集設備マスタ':(0.5,0.25,0.75,'C','設備コードの対応表'),
'04_08_募集設備詳細マスタ':(0.5,0.25,0.75,'C',''),
'05_01_物件契約情報_作業中':(4,3,6,'B','管理受託契約の本体。コード項目17・「作業中」の版(確定後に増減あり)'),
'05_02_物件契約_オーナー情報':(1.5,1,2,'B','必須23項目。送金先口座を含む'),
'05_03_所有者契約マスタ':(0.5,0.5,1,'B',''),
'05_05_管理料パターンマスタ':(1,0.5,1.5,'B','現行 M_HEYA_KANRI_TESURYO 等(料率・定額の計算方法の対応)'),
'05_06_物件科目マスタ':(1.5,1,2,'B','現行 C_KAMOKU(科目コードの対応表)'),
'05_07_物件契約情報_保証サービス':(0.5,0.5,1,'B','現行 M_BUKKEN_HOSHO'),
'06_01_賃貸契約情報':(8,6,11,'A','192項目・必須36・コード20。J-Rent の7つの表(契約履歴・契約計上・契約者情報)に展開。契約者・保証人・同居者・駐車場・保険・更新を含む'),
'06_02_契約料金ファイル':(3,2,4.5,'A','現行 M_HEYA_SEIKYU 等。月額の賃料・共益費・駐車場等の金額照合'),
'06_03_敷金管理ファイル':(2,1.5,3,'A','預り敷金の残高。金額照合'),
'06_05_入居者情報マスタ':(1,0.5,1.5,'A','現行 M_KEIYAKUSHA_DOKYOSHA 等'),
'06_10_振替個別設定マスタ':(2,1.5,3,'A','口座振替の口座(現行 M_KEIYAKUSHA_SEIKYU_KOZA)。金融機関コードの確認'),
}
GN={'A':'A 入居中の賃貸契約(ご依頼の範囲)','B':'B 管理契約(オーナーとの契約)','C':'C 募集(物件・部屋の付帯情報)','D':'D 5マスタ(見積済み)の版の差分'}
wb=openpyxl.Workbook()
def cell(ws,r,c,v,bold=False,fill=None,wrap=True,size=10,color=None,align=None):
    x=ws.cell(r,c,v); x.font=Font(name=F,size=size,bold=bold,color=color); x.border=B
    x.alignment=Alignment(wrap_text=wrap,vertical='top',horizontal=align); 
    if fill: x.fill=fill
    return x
# --- 明細
ws=wb.active; ws.title='明細'
ws['A1']='移行データ定義(27ファイル)ごとの工数'; ws['A1'].font=Font(name=F,size=14,bold=True)
ws['A2']='単位: 人日。1ファイルの工数 = 仕様の対応づけ・コード変換・プログラム作成・単体の検証。全体の検証・取込テスト・管理は「見積」シートで別に計上'; ws['A2'].font=Font(name=F,size=9)
H=['区分','ファイル','項目数','必須','コード項目','標準','下限','上限','備考']; W=[30,34,8,8,10,8,8,8,60]
for i,(h,w) in enumerate(zip(H,W),1):
    cell(ws,4,i,h,True,HEAD,color='FFFFFF'); ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width=w
r=5; tot={}
for g in 'ABCD':
    for folder,name,n,req,code in rows:
        e=E[name]
        if e[3]!=g: continue
        vals=[GN[g],name,int(n),int(req),int(code),e[0],e[1],e[2],e[4]]
        for i,v in enumerate(vals,1): cell(ws,r,i,v,align='right' if 3<=i<=8 else None)
        ws.row_dimensions[r].height=max(18,math.ceil(len(e[4])/(60*0.52))*15+6)
        t=tot.setdefault(g,[0,0,0,0]); t[0]+=e[0];t[1]+=e[1];t[2]+=e[2];t[3]+=int(n)
        r+=1
    t=tot[g]
    for i,v in enumerate([GN[g]+' 小計','',t[3],'','',t[0],t[1],t[2],''],1): cell(ws,r,i,v,True,SUB,align='right' if 3<=i<=8 else None)
    r+=1
ws.freeze_panes='A5'
# --- 見積
s=wb.create_sheet('見積',0)
s['A1']='ライフコーポレーション様 J-Rent 移行 追加見積(移行データ定義 受領版)'; s['A1'].font=Font(name=F,size=14,bold=True)
s['A2']='作成: 2026年12月3日 / 株式会社リュウズシステム / 単位: 人日(移行作業担当者の工数。業務部門側の作業は別枠)'; s['A2'].font=Font(name=F,size=9)
for col,w in zip('ABCDE',[44,12,12,12,60]): s.column_dimensions[col].width=w
def block(r0,title,items,note):
    cell(s,r0,1,title,True,HEAD,color='FFFFFF'); 
    for c,h in zip(range(2,6),['標準','下限','上限','内容']): cell(s,r0,c,h,True,HEAD,color='FFFFFF')
    r=r0+1; st=[0,0,0]
    for name,a,b,c,desc in items:
        for i,v in enumerate([name,a,b,c,desc],1): cell(s,r,i,v,align='right' if 2<=i<=4 else None)
        s.row_dimensions[r].height=max(18,math.ceil(len(desc)/(60*0.52))*15+6); st=[st[0]+a,st[1]+b,st[2]+c]; r+=1
    m=[round(x*0.15*2)/2 for x in st]
    for i,v in enumerate(['管理(打合せ・進捗報告・課題管理。上の約15%)',m[0],m[1],m[2],''],1): cell(s,r,i,v,align='right' if 2<=i<=4 else None)
    r+=1; T=[st[i]+m[i] for i in range(3)]
    for i,v in enumerate(['合計',T[0],T[1],T[2],note],1): cell(s,r,i,v,True,SUB,align='right' if 2<=i<=4 else None)
    s.row_dimensions[r].height=50
    return r+2,T
A,Bg,C,D=tot['A'],tot['B'],tot['C'],tot['D']
r,T1=block(4,'案1 入居中の賃貸契約(ご依頼の範囲)',[
 ('A 賃貸契約 5ファイル(明細)',A[0],A[1],A[2],'賃貸契約情報・契約料金・敷金管理・入居者情報・振替個別設定'),
 ('D 5マスタの版の差分(明細)',D[0],D[1],D[2],'顧客・物件・部屋マスタの項目追加(物件・部屋は「調整中」の版)'),
 ('全体の検証・照合',2,1.5,3,'件数・金額(賃料・敷金)の照合、マスタとのひも付けの確認'),
 ('J-Rent 側の取込テスト対応(1回分)',1.5,1,3,'取込エラーの調査・修正。追加1回あたり1〜2人日'),
],'11/30 の概算(17人日・12〜25.5)からの増: 賃貸契約情報が192項目・J-Rent の7つの表に展開すること、口座振替(振替個別設定)が定義に含まれたため')
r,T2=block(r,'案2 定義書の全27ファイル(案1+管理契約+募集)',[
 ('A 賃貸契約 5ファイル',A[0],A[1],A[2],''),
 ('B 管理契約 6ファイル',Bg[0],Bg[1],Bg[2],'物件契約情報(作業中の版)・オーナー情報・所有者契約・管理料パターン・物件科目・保証サービス'),
 ('C 募集 11ファイル',C[0],C[1],C[2],'鍵・登記簿・路線・入居時連絡先・ゴミ出し・周辺施設・駐車場・部屋設備・部屋料金・募集設備'),
 ('D 5マスタの版の差分',D[0],D[1],D[2],''),
 ('全体の検証・照合',3.5,2.5,5,'件数・金額の照合、ファイル間のひも付けの確認'),
 ('J-Rent 側の取込テスト対応(1回分)',2.5,1.5,4,'追加1回あたり1〜2人日'),
],'')
cell(s,r,1,'参考: 既にご提示の5マスタの見積 26.5人日(18〜40)とは別です。リハーサル・本番移行の当日作業は、5マスタの見積の工程10・11 にまとめて行う前提です(移行ファイルが増えた分の手順・検証の増は上の「全体の検証」に含む)。',False,NOTE)
s.merge_cells(start_row=r,start_column=1,end_row=r,end_column=5); s.row_dimensions[r].height=48
# --- 前提
p=wb.create_sheet('前提・確認事項')
p.column_dimensions['A'].width=14; p.column_dimensions['B'].width=100
items=[('前提','J-Rent の移行データ定義書(2026/12 受領・27ファイル)に沿って、現行システム(FudosanDB)から CSV を作成する。移行対象は入居中の契約(退去済みの契約・請求・入金の履歴は含まない)'),
('前提','コード名称区分(用途・処理区分など)の変換表は、J-Rent のコード一覧の提供を前提に当社で作成する'),
('前提','データの誤りの修正(住所・カナ・口座など)は業務部門で行う(当社はエラー一覧を作成)'),
('含まない','請求・入金・滞納の履歴、退去済み・解約済みの契約、画像・添付ファイル、J-Rent 側の作業'),
('幅の要因','「調整中」「作業中」の定義(物件マスタ・部屋マスタ・物件契約情報)が確定した後に、項目が増減する可能性'),
('幅の要因','本番データのエラー件数(特に契約者・保証人の住所・カナ、口座振替の口座)'),
('幅の要因','J-Rent の取込テストの回数'),
('要確認','移行の範囲は案1(入居中の賃貸契約)か、案2(管理契約・募集を含む全ファイル)か'),
('要確認','路線・周辺施設・鍵: 現行システムに対応するデータが無い可能性がある。無い場合は空で出すか、移行の対象外にするか'),
('要確認','管理契約(05_01 など)と管理料パターン: 現行の管理手数料の持ち方(部屋ごと・科目ごと)と J-Rent の持ち方の違い'),
('要確認','契約料金・敷金: 移行の基準日(どの月の時点の金額・残高を移すか)'),
('要確認','口座振替: 金融機関・支店コード、ゆうちょの口座の扱い(5マスタの確認事項と共通)')]
for i,h in enumerate(['区分','内容'],1): cell(p,1,i,h,True,HEAD,color='FFFFFF')
for j,(a,b) in enumerate(items,2):
    cell(p,j,1,a); cell(p,j,2,b); p.row_dimensions[j].height=max(18,math.ceil(len(b)/(100*0.52))*15+6)
for _ws in wb:
    _ws.page_setup.orientation='landscape'; _ws.page_setup.paperSize=9; _ws.sheet_properties.pageSetUpPr.fitToPage=True; _ws.page_setup.fitToWidth=1; _ws.page_setup.fitToHeight=0
wb.save('/home/user/mypro/deliverables/ライフ_JRent移行_追加見積_20261203.xlsx')
print('A',A,'B',Bg,'C',C,'D',D,'T1',T1,'T2',T2)
