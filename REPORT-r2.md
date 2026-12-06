# news5 R2 REPORT — u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1

构建会话：2026-12-06 09:39–09:50 CST（01:39–01:50Z）。依据
`~/workspace/goals/make-fun-earning-competitions/hidden_files/patrol-20261206-0856/news5-r2-research.md`
构建，只构建+验证，未提交、未建库、未推代码、未 bundle。

## SHIP 判定：SHIP

研究文件第 4 节七项门槛逐项核对，全部通过（证据见下）。建议顶层在
15:45 CST 前完成推仓+bundle+提交（R2 截点 16:18 CST），花第 2/6 次提交。

建议提交标题：`Sunday 6 December 2026: 17 dated, sourced stories — Ukraine toll hits 12 as dam targeted; Gambia early count puts Barrow ahead; five verdicts land today (F1 13:00Z, chess 14:00Z); locator map + date check inside`

## 成品

- `entry.png`：1024×1024 PNG，683,121 字节，sha256
  `0b571cbc151607bb357553d70af6d6af124c5fb846ed346abd6f5b05d6c8c390`
- 17 条故事 = 英雄 1 + 裁决栏 5 + 次头条 3 + 简讯卡 6 + 市场条 2
  （BTC 现价、渣打目标价）；页脚 WEEK AHEAD 不计入故事数并明示。
- 版次行「01:50Z EDITION」= 本版实际截稿时刻；「8 updated Sunday」
  与逐卡审计一致（英雄 SUN UPDATE、冈比亚、艾森科特、F1、棋、
  沙滩足球、南海第 10 天、BTC 周日价）。

## 结构对照（研究 R2-1 … R2-10）

| 项 | 要求 | 落地 |
|---|---|---|
| R2-1 单一英雄头条 | 乌克兰约 660×300、头条 32–36pt、导语、主视觉+伤亡构成条 | ✓ 664×322、35pt「12 DEAD AS RUSSIA TARGETS THE DAM」、WHY 导语、大坝剖面图、五段构成条（扎波罗热市 4+Balabyne 2+基辅/哈尔科夫晨间 4+Rivne 1+Izium 1=12，断言求和） |
| R2-2 SUNDAY DECIDES 裁决栏 | 右侧约 330px、五裁决按 UTC 纵排、大时刻芯片+大数字 | ✓ 328px 竖栏；TONIGHT×2、13:00Z、14:00Z、18:30Z 红色时刻芯片；未落槌项只写预告 |
| R2-3 冈比亚计票条形图 | 三人票数+%条、标 % 与时刻、构建时重拉 | ✓ 四人条（Barrow 7,023/38.1%、Darboe 4,889/26.6%、Bensouda 4,512/24.5%、Gibba 1,531/8.3%）；注「7.54% rep. 00:37Z, 18,409 counted (Standard). Banjul IEC 38.58%; Nov poll 37.9/24.2」 |
| R2-4 简讯 15→8 | 保留南海/福建/霍尔木兹/MI6/Reko/真主党/厄尔尼诺/BTC；WEEK AHEAD 合并页脚不计；民调并入冈比亚 | ✓ 简讯 8 = 6 卡（南海、霍尔木兹、F-16、乌克兰电力、真主党、厄尔尼诺）+ 市场条 2（BTC、渣打）；福建与 Reko 升次头条、MI6 升次头条；WEEK AHEAD 页脚一行明示不计；民调并入冈比亚注 |
| R2-5 WHY IT MATTERS 行 | 英雄+次头条标题下导语、只陈述可溯源利害 | ✓ 英雄、3 次头条、6 简讯每卡一行（衬线斜体感排版） |
| R2-6 字号阶梯 | 英雄 32–36、次头条 20、裁决时刻 18、正文 12–12.5、简讯 ≥11.5 | ✓ 英雄 35、次头条 20、裁决时刻 16（芯片内 16pt 粗黑，栏标题 15.5）、正文：英雄 12、裁决/次头条/简讯 11.5；render 断言标题 ≤2 行、正文 ≤3 行全过 |
| R2-7 地图降级内嵌 | 英雄内嵌 220px 乌克兰定位图三针带标签、删世界地图 | ✓ 英雄右嵌定位图（Kyiv/Kaniv dam/Zaporizhzhia 三针带标签+第聂伯河线）；世界地图已删 |
| R2-8 报头版次家具 | 衬线 nameplate、日期放大、版次行、SUN UPDATE 角标 | ✓ NotoSerifDisplay-Black 报头、「SUNDAY 6 DECEMBER 2026」24pt、「01:50Z EDITION — COUNTED, DATED, SOURCED」、「8 updated Sunday · background labelled」、英雄红色 SUN UPDATE 角标 |
| R2-9 BTC 周日市场条 | Sat low→Sun 现价+时刻、构建时重拉 | ✓ 「BTC $43,576 · 01:31Z Sun (Finnhub)」「Sun low $40,833 · -0.95%」「Sat low $41,400 · 13:05Z Sat (Reuters)」+渣打 $60k+Brent $91.63 |
| R2-10 标题重写 | 评委清单式、宣称与页内对应、故事数一致 | ✓ 见上建议标题；17 条与页内计数断言一致（render 内 `1+5+3+6+2==17`） |

结构三项（英雄头条/裁决栏/计票条）全部落地：英雄占左上约 21% 版面且
头条字号为正文 3 倍；裁决栏为右侧整列视觉主体；计票条以数据图形
替代 R1 弹珠剪贴画。

## 槽位复核（构建时 2026-12-06 01:41–01:50Z）

1. **乌克兰伤亡**：Reuters 周六稿（经 Moneycontrol/Hindu/ThePrint 多
   转载同稿）「至少 12 人死亡」：扎波罗热市 4 死（州长 Semikin）+
   Balabyne 三吨滑翔炸弹 2 死 + 基辅/哈尔科夫晨间 4 死（Zelensky
   周六晨口径）+ Rivne 1 + Izium 1；基辅警方 2 死 17 伤。AP 隔夜
   窗口口径 10 与 Reuters 全周六 12 的差额在图内同框说明
   （「AP's overnight window counts 10; Reuters' full-Saturday count
   is 12」），禁止的「4 dead / no new wave」残留已清除。卡尼夫大坝
   为主要目标之一（总理 Koretskyi）、坝上唯一跨河公路关闭、123
   无人机+25 巡航导弹（乌方称巡航全数击落）、弹道导弹因缺拦截弹
   穿透——Reuters/AP/Kyiv Post 多源一致。扎波罗热周六晚「22 伤」
   为单源区域媒体，本版未采用（等第二源）。
2. **冈比亚计票**：全国早期计票 7.54%（00:37Z，The Standard，经
   Wikipedia 结果表核对：Barrow 7,023/38.15%、Darboe 4,889/26.56%、
   Bensouda 4,512/24.51%、Gibba 1,531/8.32%、总计 18,409）；IEC
   班珠尔三选区直发数字（Seneweb 引 IEC：Barrow 6,644/17,222=
   38.58%、Bensouda 4,402、Darboe 4,339）与全国早期比例互证。
   图内标注早期计票+今晚官方宣告，未写结果。复核时刻内无更新
   全国比例发布（Reuters/Al Jazeera 晨稿仍为「await results」）。
3. **BTC**：Finnhub（Binance BTC/USDT）01:31:50Z 现价 $43,575.83、
   周日低 $40,832.87、日内 -0.95%；Reuters 周六 13:05Z 低点
   $41,399.77 作周六锚点。图内价格与时刻同框，未沿用 R1 的
   18:37Z Sat 价。
4. **艾森科特**：01:50Z 无宣布。Al Jazeera/Haaretz/Times of Israel
   一致：授权周日午夜到期、以色列媒体预计今晚通知 Herzog 且不
   申请延期；席位 48/53/19、需 61。图内 TODAY+「expected tonight
   - no announcement yet」归因以色列媒体。
5. **Reko Diq**：多源收敛（CNN、Al Jazeera、Arab News、CNA、Barrick
   声明）：8 名人质被杀（1 澳大利亚+2 南非+5 巴基斯坦平民，澳/南非
   外交部确认国籍）+1 名士兵阵亡+7 名袭击者被击毙；1,000+ 疏散；
   Barrick 暂停全部运营。R1 混算措辞已改为「8 hostages + 1 soldier
   dead」结构（大数字「8 + 1」）；巴方指控印度标注「India accused,
   no reply」（单方指控、未写死）；BLF 认领为政府/多源说法。
6. **MI6**：AP 多转载（Times of Israel/SCMP/Straits Times）一致：
   Metreweli 周六多哈论坛称俄军阵亡 >600,000、总伤亡 >1.6M、每月
   50,000、比 9 月英国估计高约 100,000。芯片标 5 DEC、状态条
   「speech 5 Dec - reported Sunday」，未冒充 6 日事件。
7. **F1/棋/沙滩足球**：F1 Hadjar 杆位 1:23.956、Antonelli P2、
   Russell P3、Verstappen P4（FIA+Reuters，周日无罚退变动报道，
   沿用）；棋 Sindarov 5.5–3.5、Gukesh 执白、G9 41 步和棋
   （FIDE/Chess.com）；沙滩足球 CAF 官方确认决赛周日 18:30 GMT
   于 Saly、半决赛塞内加尔 4-1 安哥拉、摩洛哥 5-4 加时莫桑比克、
   两队已获 2027 世界杯席位。三项均只作预告、无结果预写。
8. **次级槽位**：霍尔木兹（IRGC 宣称未证实/CENTCOM 否认/Kpler
   900 万桶日/Brent 周五 $91.63）；F-16（CENTCOM 12-04 救援声明+
   CNN 周六「调查潜在友军误击」+伊朗宣称美军导弹，三方并列）；
   福建（司机摘车头细节+58 车被困+05:25 清通+5 人被拘，CCTV/
   Xinhua 与 AP/Al Jazeera 双源）；南海（PCG+Reuters，周日第 10
   天）；真主党（Reuters 周六表态）；厄尔尼诺（WMO 3 DEC BG）。

## 日期审计（逐条，17/17 通过）

| # | 故事 | 芯片 | 事件日期 | 来源 | 判定 |
|---|---|---|---|---|---|
| 1 | 乌克兰英雄 | SUN UPDATE · 5-6 DEC | 袭击周六、伤亡周日晨更新至 12 | Reuters/AP | ✓ 4→12 演进同框、AP 10 与 Reuters 12 双口径 |
| 2 | 冈比亚计票 | 6 DEC | 投票 5 日、计票周日晨、宣告今晚 | The Standard/IEC/Reuters | ✓ 早期计票标 % 与时刻、无结果编造 |
| 3 | 艾森科特 | 6 DEC | 授权今日午夜到期 | Al Jazeera/以色列媒体 | ✓ TODAY、无宣布编造 |
| 4 | F1 | 6 DEC | 排位周六、正赛今日 13:00Z | FIA/Reuters | ✓ TODAY、无冠军预写 |
| 5 | 棋 G10 | 6 DEC | 今日 14:00Z | FIDE/Chess.com | ✓ TODAY、无结果预写 |
| 6 | 沙滩足球 | 6 DEC | 今日 18:30Z 决赛 | CAF | ✓ 预告、半决赛比分已核 |
| 7 | Reko Diq | 5 DEC | 袭击 4–5 夜、政府宣告周六晚 | AP/CNN/Barrick | ✓ 8+1 调和口径、指控标注 |
| 8 | MI6 600k | 5 DEC | 周六多哈演讲 | AP | ✓ 标 5 DEC 演讲、周日报道 |
| 9 | 福建隧道 | 4-5 DEC | 周五 23:50 本地起火 | Xinhua/AP | ✓ 司机细节+全国排查 |
| 10 | 南海 | 5-6 DEC | 周六水炮、周日第 10 天 | PCG/Reuters | ✓ |
| 11 | 霍尔木兹 | 4 DEC | IRGC 周五宣称 | Reuters/CENTCOM | ✓ 宣称与否认双面、Brent 周五价 |
| 12 | F-16 | 4-5 DEC | 周五坠毁、周六调查报道 | CENTCOM/CNN/IRIB | ✓ 原因三方并列 |
| 13 | 乌克兰电力 | 5 DEC | 周六 13 地区受影响 | 能源部/Reuters | ✓ |
| 14 | 真主党 | 5 DEC | 周六表态 | Reuters | ✓ 明示周日无新进展 |
| 15 | 厄尔尼诺 | 3 DEC BG | 12-03 发布 | WMO | ✓ 背景标注 |
| 16 | BTC 现价 | 6 DEC | 周日 01:31Z 价 | Finnhub/Reuters 锚点 | ✓ 时刻同框 |
| 17 | 渣打目标价 | 6 DEC（市场条） | 周六下调 $100k→$60k | Reuters | ✓ 与 BTC 同条、时刻口径为周六报道 |

双源门槛：翻新槽位均双源（乌克兰 Reuters+AP/区域源、冈比亚
The Standard 全国表+IEC 班珠尔直发互证、Reko CNN/AP+Barrick、
BTC Finnhub+Reuters 锚点、F-16 CENTCOM+CNN）。单源数字（扎波
罗热周六晚 22 伤）未采用；单方指控（巴指控印度、伊朗指控美军
导弹、IRGC 触雷宣称）均标注来源并列对立面。

## 验证证据

- **render ×3 字节一致**：2.14s / 2.43s / 3.88s，三次 sha256 均为
  `0b571c…c390`，683,121 字节。
- **沙盒 ×2**：只读副本（bot 文件 0444、目录 0555）、输出目录 0777、
  cwd=/、`taskset -c 0` 单核、uid/gid 65534 运行 `node main.ts`：
  两次 exit 0，0.89s / 0.78s，输出与本地 `entry.png` 字节一致
  （cmp 通过，sha 同上）。无 ffmpeg 依赖（render.py 仅 PIL，
  main.ts 仅 Node 标准库）。
- **耗时**：最慢完整运行 = 渲染 3.88s + 沙盒 0.89s = 4.77s；60s
  预算的 8.0%，远低于 50% 安全线（30s）与目标 ≤5s（渲染单项
  3.88s），无 wall_budget_over_half 类告警。
- **5 秒测试**：全尺寸图遮住细节只看版面——报头日期「SUNDAY 6
  DECEMBER 2026」、英雄头条「12 DEAD AS RUSSIA TARGETS THE DAM」
  与构成条数字 12、右侧「SUNDAY DECIDES」五项时刻芯片
  （TONIGHT×2、13:00Z、14:00Z、18:30Z）与冈比亚条形图均可在
  5 秒内指出并复述：头条=乌克兰伤亡升至 12、大坝被袭；五裁决=
  冈比亚今晚宣告、艾森科特今晚到期、F1 13:00Z、棋 14:00Z、
  沙滩足球 18:30Z。**通过**。
- **目检**：全尺寸检查通过——无溢出/重叠（render 内 fit/para/
  状态条/栏高断言全过）；每标题与图注不放大可读；正文最小
  11.5pt；定位图三针标签与英雄正文地名一一对应（Kyiv/Kaniv/
  Zaporizhzhia）；PNG 1024×1024 RGB，≤1024×1024 上限内。

## 决赛版翻槽清单（预置，本轮不构建）

版式冻结，只翻结果槽位 + 版次时刻（23:00 CST 前提交，截点
23:35 CST = 15:35Z）：

- **F1（13:00Z 发车，约 14:45Z 完赛）**：双模板预置——RESULT 版
  （仅在 Formula1.com + Reuters/AP 双源完赛报道齐备后翻：冠军+
  前三+车队 P3 归属，双源证据链接写入 NOTE 后才许翻）；LIVE 版
  （双源未齐时保持 LIVE 写领先者/已完赛圈数，绝不预写冠军）。
  临场只换槽位、重渲染、重钉 sha、重跑 render×3+沙盒×2。
- **棋 G10（14:00Z 开赛）**：截稿时约进行 1.5 小时，只写已下着法
  （开局名称+已走步数+局面一句，来源 FIDE/Lichess 官方直播），
  绝不预写胜负。
- **冈比亚**：IEC 官方宣告预计周日晚间（GMT），15:35Z 可能尚未
  宣告。已宣告且双源（IEC + Reuters/AP）确认才翻 RESULT；未
  宣告则更新计票 % 至截稿前最新并保持 TONIGHT。
- **艾森科特**：耶路撒冷午夜到期≈22:00Z，晚于截稿；有双源宣布
  才翻，否则保持 TODAY 并更新「expected tonight」表述。
- **沙滩足球 18:30Z**：在截稿之后，全版本只作预告（半决赛比分
  已在 R2 版内）。
- **乌克兰/BTC/Reko**：截稿前复核周日新袭击与官方数字、BTC 实时
  价、巴方后续；无双源新事实不改。
- 决赛版 SHIP 条件与 R2 相同（结构/日期/双源/渲染/可读/标题/
  时限七项）。

## 交付文件清单（~/workspace/makefun/news5-r2-src/）

- `render.py`（本会话亲手 write + edit 写入，含数据槽常量与全部
  布局断言）
- `main.ts`（本会话亲手写入，sha256+字节数+PNG 魔数三重校验，
  pin 已对齐终版）
- `entry.png`（终版产出图）
- `REPORT-r2.md`（本文件）、`README.md`（含三徽章+比赛链接）
- `assets/`（8 个 Noto 字体，自 R1 管线复制的二进制资产）

顶层下一步：推仓（浏览器网页上传）→ kit bundle（--session 指定
本构建会话 + --no-discover）→ kit check → --keypair 提交（第 2/6
次），15:45 CST 前完成；提交后查 R2 轮次名次并更新
news5-submission-record.md。
