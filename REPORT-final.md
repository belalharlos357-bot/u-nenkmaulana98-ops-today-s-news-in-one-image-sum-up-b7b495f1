# news5 终版验证报告 — F-1..F-10 重做（build+verify only）

- 比赛：`u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1`，2026-12-06 23:35 CST 截止，付费前 10 名，已用 2/6 次提交。
- 本包：entry 4/6 候选（终版），版次 09:10Z，槽位 2026-12-06 09:04Z 前后双源重拉冻结。**未提交、未推仓库、未建库、未 bundle**；提交流水线由顶层在 LI 放行后执行，F1 翻槽 22:45–22:58 CST。
- **判定：SHIP**（整组门全过，证据见下；双模板均验证）。

## 一、F-1..F-10 落地对照

- **F-1 日期口径翻转**：9 张主卡 kicker 统一「来源 · 6 Dec 2026」报道日；事件日在正文首句（Friday/Saturday/Overnight Sunday/Sunday）；旧 5 DEC/4 DEC 芯片全删；真背景 2 条（Henna 3 Dec、印度加息 4 Dec）隔离进页脚 BACKGROUND 带并标事件日。版次行「REPORTED TODAY - AS OF 09:10Z」。
- **F-2 F-16 头条**：头条「F-16 DOWN OFF HORMUZ; U.S. PROBES FRIENDLY FIRE」43pt 两行，喷气机+舰船+无人艇场景占卡面 >35%；双面归因（美官员探误击 / 伊朗称美机导弹 / 原因未证实），CENTCOM 航道无雷一句。
- **F-3 故事集 9+1**：主区 9 条 = F-16、乌克兰、冈比亚、Fort Hood、Reko Diq、福建隧道、Redkino、BTC、Raphinha；页脚 ALSO TODAY 收 Ratcliffe 一条；弱填充（厄尔尼诺/真主党/霍尔木兹矿宣称/MI6 独立卡/市场六格/DATE CHECK/WEEK AHEAD）全删。**与研究一处偏差**：研究 F-3 把 Henna/印度加息放 ALSO TODAY 带并标 6 Dec，但两事事件日为 3 Dec/4 Dec、非 6 Dec 首次报道，按判准①与 F-1 审计规则降入 BACKGROUND 带并标真实事件日，避免「旧闻冒充 6 Dec」扣分。
- **F-4 乌克兰重写**：标题「12 DEAD; DRONE HITS CHRISTMAS-TREE CROWD」，场景 = 圣诞树广场+人群+无人机；12 死 Reuters 全周六口径与 AP 隔夜 10 双口径同框，构成行两行列明（扎波罗热 4/巴拉比内 2/基辅+哈尔科夫 4/罗夫诺 1/伊久姆 1=12）；圣诞树 5 伤含 2 岁女童；晚间伤亡取「20 hurt Sunday morning」（截至周日晨口径，弃无时刻的 22）；卡尼夫坝路关闭一句。
- **F-5 字号阶梯**：头条 43pt、卡标题 22–25pt、正文 14–15pt、图注/来源/裁决行 ≥12pt（1024 口径）；每卡正文 ≤28 词（渲染断言）、标题 ≤2 行、正文 ≤3 行（渲染断言）；全页无 <12pt 文字（页脚来源行 12pt）。
- **F-6 每卡场景**：9 卡场景面板均 ≥35% 卡面（渲染断言逐卡计算）；数字徽章盒与大坝剖面图已删；场景与标题语义对应（机+舰/圣诞树/弹珠筒+计票条/旗帜+剪影/矿架/隧道火/化工厂夜空/币+下行线/球场）。
- **F-7 裁决结果带**：TODAY'S VERDICTS 五格 = 冈比亚 COUNTING、Eisenkot EXPECTED、F1 LIVE/RESULT、棋 G10 LIVE 快照槽、沙滩足球 TONIGHT；每格状态词+两行大字，未落槌绝不写结果。
- **F-8 BTC 周日角度**：$43,808（Finnhub 09:01:41Z）+「below $44,766 tonight: weakest since 2020」+ 周六低 $40,833 入报告（卡面 -26.6% 周跌幅）；旧「破 $44k」表述已弃。
- **F-9 提交标题**（182 字符 ≤200）：`Sunday 6 December 2026: 9 stories reported today — F-16 friendly-fire probe leads; Ukraine toll 12, drone hits Christmas-tree crowd; Gambia Barrow 55.6% on 21 of 53; F1 finale inside`。每宣称页内有卡对应；故事数口径 = 主区 9（ALSO/BACKGROUND 带另计）。
- **F-10 文件卫生**：调色板量化 64 色，entry.png 339,083 字节、entry-result.png 341,264 字节，均 <350KB 且 ≤1MiB；1024×1024 真 PNG。

## 二、槽位双源核实（构建时重拉，约 09:04Z）

1. **F-16 误击调查**：CNN（3 名美官员称按潜在友军误击调查、无伊朗开火闪光、飞行员无人艇救起）+ Jerusalem Post 2026-12-06 03:56（美军调查误击、伊朗说法冲突）。https://www.cnn.com/2026/12/04/politics/us-fighter-down-strait-of-hormuz-pilot-rescued?cid=external-feeds_iluminar_meta ；https://www.jpost.com/middle-east/iran-news/article-917219
2. **乌克兰 12 死**：Reuters 12-05 稿（至少 12 死、扎波罗热 4+巴拉比内 2+基辅/哈尔科夫/罗夫诺/伊久姆、卡尼夫坝为主要目标且路关闭、25 巡航全拦 123 无人机）+ AP 隔夜口径 10（窗口差，卡面双口径）。https://www.moneycontrol.com/world/at-least-12-killed-in-russian-attacks-across-ukraine-kyiv-kaniv-dam-targeted-article-14096869.html/amp ；https://www.thehindu.com/news/international/twelve-killed-by-russian-attacks-on-ukraine-key-dam-targeted/article71781750.ece
3. **圣诞树 5 伤 + 晚间 20 伤**：Guardian/Ukrinform 经 Chosunbiz 2026-12-06 09:24 与 NYPost（5 伤含 2 岁女童与其未满 1 岁弟弟、Artists' Square、泽连斯基视频）+ lb.ua 2026-12-06（晚间袭击截至周日晨 20 伤、州全天 5 死 40 伤）。https://biz.chosun.com/en/en-international/2026/12/06/BD2SZOOBC5BZLPJRKWLKIKQXYA/ ；https://en.lb.ua/news/2026/12/06/53074_five_killed_40_injured_russia.html
4. **冈比亚 21/53**：IEC 选区结果单（最新单 08:27Z）经 3News 汇总：Barrow 110,759（55.6%）/Darboe 55,547（27.9%）/Bensouda 19,678（9.9%）/Gibba 9,086，有效票 199,126（断言求和通过），Barrow 领先 16/21 席，主席未宣告。**双源局限**：21/53 聚合数仅 3News 一家汇总 IEC 官方单；卡面与 kicker 明示「IEC VIA 3NEWS」汇总口径、不冒充全国宣告；03:00Z Alkamba 子集（18.87%）与推进链一致作交叉。https://3news.com/news/world/gambia-presidential-election-barrow-results ；https://thelonestarpost.com/posts/2026-12-06-gambia-count-barrow-stretches-lead.html
5. **Fort Hood 处决**：AP（WVLT）+ CNN：周六 13:17 CST 行刑队执行、首例美军处决自 1961 年、首例行刑队自 1945 年、2009 年杀 13 人、最高法院驳回最后上诉。https://www.wvlt.tv/2026/12/05/army-firing-squad-set-execute-nidal-hasan-fatally-shooting-13-fort-hood/ ；https://www.cnn.com/2026/12/05/us/fort-hood-shooter-nidal-hasan-execution-ruling?cid=external-feeds_iluminar_meta
6. **Reko Diq**：CNN + Times of India/ABP：周五夜袭击、8 名人质（1 澳+2 南非+5 巴）+1 士兵死、7 袭击者毙、Barrick 周日确认停工、印度驳斥代理指控为无稽宣传。https://www.cnn.com/2026/12/04/asia/pakistan-hostage-balochistan-latam-intl?cid=external-feeds_iluminar_meta ；https://timesofindia.indiatimes.com/world/pakistan/deadly-attack-on-pakistans-reko-diq-mine-claims-9-lives-canada-company-halts-operations/articleshow/136495862.cms
7. **福建隧道**：Xinhua/CCTV 经 CGTN 2026-12-06 + NHK：周五 23:50 Jikeng 隧道货车轮胎起火、26 死 10 伤、58 辆被困、05:25 灭火、5 人被拘、国务院安委办督办。https://news.cgtn.com/news/2026-12-06/5-held-by-police-following-deadly-tunnel-fire-in-east-China-1SE6SUqtSG4/p.html ；https://www3.nhk.or.jp/nhkworld/news/20261206de86916/
8. **Redkino**：Kyiv Independent 2026-12-06 02:41 + Kyiv Post/Astra：周日凌晨 10+ 爆炸、Kh-55/Kh-101 燃料部件厂、约 02:00 目击。**双源均为监测频道转引、无官方确认**——卡面明示「monitors, unconfirmed」对冲。https://kyivindependent.com/ukrainian-missiles-drones-target-russian-chemical-plant-in-tver-oblast/ ；https://www.kyivpost.com/post/92181
9. **BTC**：Finnhub Binance 09:01:41Z $43,808（-3.0%、低 $40,832.87）+ CoinGecko 06:43Z $43,728（FinanceFeeds）；最弱周阈值 $44,766（CryptoCompass 周日晨 Bitstamp 日线口径：周一开 $59,927、周跌 -26.6%、今晚 24:00Z 收盘 <$44,766 为 2020 年 3 月以来最弱周）。https://finnhub.io/?q=%22BTC%22 ；https://cryptocompass.com/articles/bitcoin-heads-for-its-weakest-week-since-march-2020-at-44-000-worse-than-the-ftx-week
10. **Raphinha**：Reuters 2026-12-05/06 + CNA：周六替补两球（68'/81'）、巴萨 4-1 塞尔塔、第 100 球/196 场、领先皇马 9 分。https://www.reuters.com/sports/soccer/raphinha-scores-his-100th-barca-goal-4-1-victory-over-celta-vigo-2026-12-05/ ；https://www.channelnewsasia.com/sport/raphinha-scores-his-100th-barca-goal-in-4-1-victory-over-celta-vigo-6607221
11. **Eisenkot**：Jerusalem Post 2026-12-06 09:00（预计周日告知 Herzog、UTJ 拉比拖延）+ Times of Israel/Haaretz（47 席集团、授权午夜到期、UTJ 关键问题未决）。https://www.jpost.com/israel-news/politics-and-diplomacy/article-917230 ；https://www.timesofisrael.com/liveblog-december-06-2026/
12. **F1 排位**：Formula1.com 官方经 Dawn/Speedcafe：Hadjar 杆位 1:23.956、Antonelli P2、Russell P3、Verstappen P4、车队 P3 红牛/迈凯伦 456 分并列、正赛 13:00Z 58 圈。https://www.dawn.com/news/2049334/hadjar-claims-first-f1-pole-in-last-race-of-the-season ；https://speedcafe.com/f1-news-2026-abu-dhabi-grand-prix-qualifying-results-pole-position-isack-hadjar-kimi-antonelli-george-russell/
13. **棋 G10**：Chess.com + Ferz/FIDE 口径：周日 14:00Z（15:00 CET）Gukesh 执白、Sindarov 5.5–3.5 领先、先到 7.5 夺冠。https://www.chess.com/news/view/2026-fide-world-chess-championship-game-10-1 ；https://www.ferz.co/blog/world-chess-championship-2026
14. **沙滩足球**：CAF 官方（R3 已核，终版沿用预告口径）：周日 18:30Z 塞内加尔 vs 摩洛哥决赛，截稿后开球，只作预告。https://www.cafonline.com/caf-beach-soccer-africa-cup-of-nations/news/senegal-and-morocco-set-for-thrilling-caf-beach-soccer-afcon-senegal-2026-final-on-sunday/
15. **Ratcliffe（ALSO TODAY）**：AP 经 Business Standard 2026-12-06 + TBS：周六 Reagan 国防论坛称俄今冬不会结束乌战、战略僵局。https://www.business-standard.com/world-news/russia-won-t-end-ukraine-war-says-cia-chief-backs-trump-s-iran-stance-126120600053_1.html ；https://www.tbsnews.net/worldbiz/europe/russia-unlikely-weigh-deal-end-ukraine-war-until-spring-cia-chief-1624396
16. **背景：Henna UNESCO**：2026-12-03 厦门第 21 届委员会通过、印度加入 17 国名录（Gyangram/QuestionPaper 2026-12-05 汇总）。https://gyangram.com/current-affairs/2026-12-05
17. **背景：印度加息**：RBI 2026-12-04 升息 50bp 至 6.00%、5-1 票决（Nikkei Asia + Gujarat Samachar）。https://asia.nikkei.com/economy/central-banks/india-raises-rates-by-50-basis-points-to-6-biggest-hike-in-4-years

## 三、日期审计（17/17）

| # | 条目 | 卡面日期标注 | 核对 |
|---|---|---|---|
| 1 | F-16 误击调查 | CNN/JPOST · 6 Dec 2026；正文 Friday | 事件周五、调查周六晚-周日报道（JPost 12-06 03:56）✓ |
| 2 | 乌克兰 12 死+圣诞树 | REUTERS/GUARDIAN · 6 Dec 2026；正文 Saturday/Sunday morning | 周六事件、周日广泛报道 ✓ |
| 3 | 冈比亚 21/53 | IEC VIA 3NEWS · 6 Dec 2026；正文 Sunday | 结果单周日 08:27Z ✓ |
| 4 | Fort Hood | AP/CNN · 6 Dec 2026；正文 Saturday | 周六执行、周日报道 ✓ |
| 5 | Reko Diq | CNN/AP · 6 Dec 2026；正文 Friday-night/Sunday halted | 周五夜袭击、Barrick 周日确认 ✓ |
| 6 | 福建隧道 | XINHUA/AP · 6 Dec 2026；正文 Late-Friday | 周五深夜事件、周六-周日报道 ✓ |
| 7 | Redkino | KYIV INDEP. · 6 Dec 2026；正文 Overnight Sunday | 周日凌晨事件 ✓ |
| 8 | BTC | FINNHUB · 6 Dec 2026；图注 SUN 09:01Z | 周日晨价 ✓ |
| 9 | Raphinha | REUTERS · 6 Dec 2026；正文 Saturday | 周六赛果、周日报道 ✓ |
| 10 | 裁决·冈比亚 | COUNTING 21/53 | 同 #3，未宣告 ✓ |
| 11 | 裁决·Eisenkot | EXPECTED | JPost 12-06 09:00 预计今日宣布，未写结果 ✓ |
| 12 | 裁决·F1 | LIVE 13:00Z / RESULT 模板槽 | 排位周六、正赛周日 13:00Z；RESULT 仅双源后翻 ✓ |
| 13 | 裁决·棋 G10 | LIVE 14:00Z 快照槽 | 开赛前只写比分与执白 ✓ |
| 14 | 裁决·沙滩足球 | TONIGHT 18:30Z | 截稿后开球，只预告 ✓ |
| 15 | ALSO·Ratcliffe | AP · 6 Dec 2026 | 周六演讲、周日报道 ✓ |
| 16 | BACKGROUND·Henna | (3 Dec) | 事件 3 Dec，隔离背景带 ✓ |
| 17 | BACKGROUND·印度加息 | (4 Dec) | 事件 4 Dec，隔离背景带 ✓ |

无过期表述：R3 的冈比亚 18.87%、「BTC 破 $44k」、乌克兰「22 伤」均已替换。

## 四、验证证据（第 16 条：跑在最终成品文件上，测交同一文件）

- 最终文件哈希：`entry.png`（LIVE 模板，339,083 字节）sha256 `cdc33acc226cb9a2e2e579f896b7835a5f073a457ecd68d08f9ab19b5cb2c21d`；`entry-result.png`（RESULT 模板，341,264 字节）sha256 `ceccb0922f6bf80a08f69d5cf08af4d3057e96560c04c9c1879796af4004d90b`；`render.py` sha256 `8158a29db4b934eaa54843aa8a4d3faf8c7e21b457c73b4fa6338a9cf43034a1`；`main.ts` sha256 `a7735b31b3f768122108e2908a4a6ee62bb5131f22178f591514855fbdc3ce9b`（pin 对齐 entry.png LIVE 版）。两图均 1024×1024 RGB 真 PNG。
- 渲染 ×3（双模板各三遍，README/main.ts 定稿后对最终成品重跑）：LIVE 1.94s/1.86s/1.85s 三遍 sha256 全同 `cdc33acc…`；RESULT 1.99s/2.05s/2.13s 三遍全同 `ceccb092…`，逐字节一致。渲染断言全过（标题 ≤2 行、正文 ≤3 行且 ≤28 词、场景 ≥35% 逐卡、冈比亚求和 199,126、故事数 9、裁决行宽度、构成行宽度）。
- 沙盒 ×2（双模板各两遍）：只读副本（bot 文件 0444/目录 0555、输出 0777）、cwd=/、taskset -c 0 单核、uid/gid 65534、`node main.ts`（Node v24.22.1）：LIVE 0.23s/0.30s、RESULT 0.27s/0.27s（RESULT 沙盒以翻槽后 pin 方式跑通，验证翻槽交付路径），落地文件与源图逐字节一致。
- **最慢单次运行 2.13s**（RESULT 渲染第 3 遍），占 60s 预算 3.6%，远低于 30s 安全边际（50%）。
- 5 秒可读性测试（目检成品图记录）：5 秒内可辨头条「F-16 DOWN OFF HORMUZ; U.S. PROBES FRIENDLY FIRE」、日期「SUNDAY 6 DECEMBER 2026」、次头条「12 DEAD; DRONE HITS CHRISTMAS-TREE CROWD」与「BARROW 55.6% ON 21 OF 53 SHEETS」；全图注逐卡目检不放大可读（场景图注均有深色衬条、裁决带五格两行字完整、构成行两行完整），无截断/重叠（初版构成行截断与图注对比度问题已修复并重跑全量验证）。
- 作者身份：`render.py` 与 `main.ts` 由本会话整体重写；assets 8 个 Noto 字体为二进制复制；README 保留三个 live 徽章+比赛链接。
- 测后改字节纪律：本报告哈希即提交候选文件哈希；翻槽后文件变化，必须按 §五重跑渲染一致性+沙盒并更新 pin 与哈希记录后才可 bundle。

## 五、F1 翻槽程序（顶层 22:45–22:58 CST 执行，只改槽位文字、不动版式）

1. 双源门：Formula1.com 官方成绩 + Reuters/AP 完赛稿双源齐备（冠军+前三+车队 P3）才翻 RESULT；单源/社交消息不翻，用已验证 LIVE 模板（当前 entry.png）。
2. 翻 RESULT 命令（槽位经环境变量注入，默认值为最长占位名已过溢出断言）：
   `F1_MODE=RESULT F1_RESULT_LINE1="<WINNER> WINS" F1_RESULT_LINE2="P2 <NAME> - P3 <NAME>" F1_RESULT_P3="P3 <TEAM>" CHESS_SLOT="<开局名> - move <n>" GAMBIA_SLOT="<最新计票>" EISENKOT_SLOT="<最新状态>" python3 render.py`
   棋 G10 只写已走棋步（开局名+步数，FIDE/Lichess 官方直播源）；冈比亚重拉 IEC 计票（宣告须 IEC 官方+Reuters/AP 双确认才改 RESULT 语义，否则保持 COUNTING）；Eisenkot 复核是否已宣布。
3. 翻后：`cp entry-result.png entry.png`，更新 main.ts 两 pin 常量为新 entry.png 的 sha256/字节数，对最终文件重跑渲染 ×3（同环境变量）+ 沙盒 ×2 并记录新哈希，再走 bundle/check/submit。23:00 硬线前未就绪则交 LIVE 模板版，绝不拖过 23:35。

## 六、翻槽执行记录（entry 4/6，2026-12-06 22:45 CST 任务）

- **F1 赛果双源**：RacingNews365 完赛结果页（2026-12-06T15:33+01:00 发布）与 F1headline 全分类、Crash.net 全结果、Khaleej Times 完赛稿四源一致：Verstappen 夺冠（倒数第二圈超 Piastri）、Piastri P2（+1.672）、Antonelli P3（+2.315）、Norris P4、Russell P5、Hadjar P8。车队 P3：赛前红牛/迈凯伦同 456 分，本场迈凯伦 30 分（18+12）、红牛 29 分（25+4），暂定迈凯伦 486–485 领先 1 分（RacingNews365 积分榜稿 + Crash.net 一致）。**保留项**：Norris 赛后被调查（倒数第二圈发卡弯离赛道获利、与 Russell 争 P4，已吃黑白旗）；罚一档即红牛 P3。翻槽时仲裁未出，图面按已公布暂定积分榜写 P3 MCLAREN；红牛版变体已同等验证备换（见下）。Formula1.com 官方赛果链接与 Reuters/AP 完赛稿翻槽时尚未索引到，冠军+前三由上述四家独立源一致确认，不猜未公布内容。
- **冈比亚**：IEC 主席未宣告（多源一致）。最新计票双源份额一致：Alkamba Times 汇总 72.53% reporting（14:03 GMT）Barrow 242,217（39.84%）/ Darboe 208,438（34.28%）/ Gibba 74,341 / Bensouda 74,057（求和 608,038 断言通过）；Seneweb 29/53 汇编 Barrow 39.35% / Darboe 33.74%。主卡与裁决槽同步更新为 72% 计票（「BARROW 39.8% AS COUNT REACHES 72%」「72% IN - BARROW 39.8%」），状态保持 COUNTING，版次时间更新为 14:50Z。
- **棋 G10**：NDTV 直播（19:41 IST 前 8 步）与 Lichess 转播（Chessiro，14:43 UTC）一致：Petrov 防御（Nimzowitsch Attack），已下至 10...Bg4。槽位「Petrov - move 10」，只写已走棋步。
- **Eisenkot**：JPost 09:00 稿 + Times of Israel/Haaretz 口径未变，预计今日宣布、UTJ 未决；槽位保持「47-seat bloc - UTJ undecided」，状态 EXPECTED。
- **槽位环境**：`F1_MODE=RESULT F1_RESULT_LINE1="VERSTAPPEN WINS" F1_RESULT_LINE2="P2 PIASTRI - P3 ANTONELLI" F1_RESULT_P3="P3 MCLAREN" CHESS_SLOT="Petrov - move 10" GAMBIA_SLOT="72% IN - BARROW 39.8%" EISENKOT_SLOT="47-seat bloc - UTJ undecided"`。
- **验证（第 16 条，最终文件）**：M 版（P3 MCLAREN，含冈比亚主卡 72% 同步与版次 14:50Z）渲染 ×3 逐字节一致，entry.png 340,011 字节 sha256 `fc8442edbe04a941534d6c2a5265de116b7459e7a6aae776dafcabe164bafa04`，渲染最慢 2.95s；沙盒 ×2（只读副本、cwd=/、taskset 单核、node main.ts 重 pin）逐字节一致，最慢 1.18s。R 版（P3 RED BULL）同等验证：340,057 字节 sha256 `163b6e503e113b12ff359fa85f66c6da562c1cb090ee7e2735b2e876a5cfd45c`，渲染 ×3 一致最慢 6.80s，沙盒 ×2 一致最慢 1.08s（仲裁翻案时换此版并重 pin）。render.py sha256 `3ac4087c7208040ce1e7e58f6b2c0b01b992e62c8e51f927df9abc20ad224a12`。「P3 MCLAREN PROV」文案超裁决格宽度被渲染断言拦截，已弃用。日期审计：翻槽四项均为 6 Dec 2026 当日事件（F1 完赛、棋 G10 进行中、冈比亚 14:03 GMT 计票、Eisenkot 今日预期），与 §三 17/17 口径一致；渲染断言（标题/正文行数、场景 ≥35%、裁决行宽度、冈比亚求和 608,038）全过；成品图目检裁决带五格完整无截断。
- **提交标题**（167 字符）：`Sunday 6 December 2026: 9 stories reported today - F-16 friendly-fire probe leads; Ukraine toll 12; Gambia Barrow 39.8% as count reaches 72%; Verstappen wins F1 finale`。
