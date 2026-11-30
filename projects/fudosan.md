# 不動産システム(賃貸管理)

> 最終更新: 2026-11-20 / ユーザー提供情報 + リポジトリ調査(推定は「推定」と明記)

## 構成
| リポジトリ | 役割 | 技術 | 備考 |
|---|---|---|---|
| FudosanSystem(未接続) | 本体(賃貸管理システム)と推定 | PHP 5.3 / Oracle、Docker(`release-container`) | ユーザーの一覧で FudosanWeb が2回書かれていたので、片方はこれの可能性(要確認) |
| [FudosanDB](https://github.com/ryussystem/FudosanDB) | 本体の DB(テーブル・PL/SQL・帳票ビュー) | Oracle | 顧客別のチケットが最も多い |
| [FudosanWeb](https://github.com/ryussystem/FudosanWeb) | 不動産WEB連携システム(`entry.life-okinawa.jp`=入居申込の受付と推定)→ 本体へ転送 | Laravel 13 / PHP 8.5 / MySQL | 現状は**ライフ向け**のみと推定 |
| [FudosanWebAPI](https://github.com/ryussystem/FudosanWebAPI) | 顧客のWebサイト・SalesForce から本体(Oracle)を参照する API | Laravel 13 / PHP 8.5 | 接続先は顧客ドメインで識別 |
| [fudosan-iko-life](https://github.com/ryussystem/fudosan-iko-life) | **ライフの J-Rent へのデータ移行** | PHP | 11/16 移行仕様・工数見積を作成 |

## 顧客
| 顧客 | チケット接頭辞(推定) | ドメイン(API 設定より) | 備考 |
|---|---|---|---|
| ライフコーポレーション | `LIFE-` | life-okinawa.jp、lifecorp.ryussystem.co.jp | チケット最多(主要顧客)。FudosanWeb も利用。**J-Rent へ移行予定** |
| 日研住宅 | `NIKKEN-` | nikkenjutaku.jp | FudosanDB で 2026-04 に帳票追加(定借関連) |
| とみや不動産 | `TOM-` | — | FudosanDB に TOM チケット多数 |
| アシストホーム | `AST-` | assist-home.com | |
| クリアス不動開発 | `CRE-`(推定) | — | 要確認 |
| (sunsun-okinawa.com) | `SUN-` | sunsun-okinawa.com | **ユーザーの一覧にない**。過去の顧客?(cybozu.sunsun-okinawa.com は利用終了の記載あり) |
| (共通) | `REMS-` | — | 製品共通の改修と推定(REMS = 不動産管理システムの製品名?) |

## 進行中の作業
- サーバー移行:CentOS 7 → Ubuntu 26.04(FudosanWeb / FudosanWebAPI。手順書・スクリプト整備済み)
- PHP の脆弱性対応の手順化(11/19)
- ライフの J-Rent 移行(fudosan-iko-life):**工数見積を顧客へ提出済み(2026-11-20 ユーザー確認)**。見積 26.5 人日(18〜40)+業務部門 3〜5 人日。見積外:残りのマスタ 3〜5・取引データ 6〜10 人日。回答待ち

## PM 観点の気づき
- **ライフコーポレーションが J-Rent へ移行する=最大顧客の離脱**の可能性。売上・保守体制・他4社への影響(共通部分の保守費の按分など)を確認したい。
- FudosanWeb がライフ専用なら、移行後に FudosanWeb をどうするか(廃止?他社展開?)の判断が必要。
- 本体(FudosanSystem)が PHP 5.3 / CentOS 6 系のコンテナで稼働しており、セキュリティ面で最もリスクが高い。

## 確認事項(ユーザーへ)
- [ ] 一覧の「FudosanWeb」重複は FudosanSystem のこと?(なら接続して調査します)
- [ ] ライフの J-Rent 移行の時期と、移行後のライフとの契約(保守は終了?)
- [ ] sunsun-okinawa.com(SUN)は現在も顧客?
- [ ] クリアス不動開発のチケット接頭辞は CRE?
- [ ] 各社の保守契約の内容(定額保守/スポット改修)と、saki-nagamine さん・k-sesoko さんとの分担

## ライフ J-Rent 移行スケジュール(顧客提示、2026-11-20 受領)
| 時期 | 内容 | 対応する工程(docs/92_工数見積.md) |
|---|---|---|
| 2026-11 | データ移行準備 | 工程1〜4 仕様確定(確認事項30件、すべて未回答)、工程6 本番での事前確認・試行実行 |
| 2026-12頃 | 基本データ(数物件分)の取り込み | 工程5 プログラム修正、工程7〜9(少量で J-Rent 取込テスト) |
| 2027-03 | 1回目データ取り込み | 工程7〜10(全件。リハーサル相当?) |
| 2027-04 | 2回目データ取り込み | 工程11(本番移行?) |

### PM 観点
- **11月の準備期間が残り10日**。確認事項30件がすべて未回答で、うち J-Rent 側の回答が要るもの(ファイル形式・桁数・コード名称マスタ等)が先決。J-Rent ベンダーへの問い合わせを急ぐ。
- ~~12月の「数物件分」の取り込みに物件を絞る機能が必要~~ → **2026-11-20 決定:物件は全件を対象**(選ぶ方が大変なため)。物件を絞る機能は作らない。12月も全件で出力する(J-Rent 側が全件のファイルで取り込みテストできるかは J-20 の回答で確認)。
- 3〜4月は、宿泊税 SaaS の稼働(2月)・facility-booking 納品(2月末)・SecuBase 稼働(4月)と重なる山場。
- 見積外(保証人などの残りのマスタ、契約・請求・入金)の扱いが未確定。

### 確認事項(ユーザーへ)
- [ ] 3月・4月の取り込みのどちらが本番移行か(4月が本番、3月はリハーサル?)。J-Rent の稼働開始日
- [ ] 12月に取り込む「数物件」はどれか、誰が選ぶか
- [ ] J-Rent 側の窓口(確認事項の問い合わせ先)
- **J-Rent への問い合わせ一覧を送付済み(2026-11-20)。回答期限 11/27**。20項目:https://claude.ai/artifact/CzhfsZDVi5HMWw1R31FBDN(2026-11-20 作成。確認事項 Q 番号との対応:J-01=Q-01, J-02=Q-02, J-03=Q-23, J-04=Q-20, J-05=Q-28, J-06=Q-03, J-07=Q-05, J-08=Q-06, J-09=Q-15, J-10=Q-18, J-11=Q-24, J-12=Q-12, J-13=Q-26, J-14=Q-17, J-15=Q-14, J-16=Q-29, J-17=Q-21, J-18=Q-22, J-19=Q-09, J-20=取込テスト)
- 2026-11-25:ライフ様(業務部門)への確認事項は送付済み(ユーザー確認)。回答待ち

## 追加見積の依頼(2026-11-30)
- ライフから移行データ作成の追加見積の依頼。対象は**入居中の契約情報**(ユーザー)
- J-Rent のレイアウトは未受領 → 概算(幅あり)で出し、定義書受領後に確定する方針を提案
- 現行の関連テーブル(FudosanDB):M_NYUKYO(55項目)・M_NYUKYO_KEIYAKU_JOHO(13)・M_KEIYAKUSHA(72)・M_KEIYAKUSHA_HOSHONIN(51)・M_KEIYAKUSHA_DOKYOSHA(26)・M_NYUKYO_CAR(20)・M_NYUKYO_HOKEN_JOHO(20)・M_KEIYAKUSHA_SEIKYU_KOZA(23)・M_KEIYAKU_KOSHIN(22)・M_HEYA_SEIKYU 等
- 概算(Claude 試算):標準 17 人日・幅 12〜25.5 人日。前提・含まないもの(請求/入金履歴・滞納・退去済み・更新履歴)は要確認
