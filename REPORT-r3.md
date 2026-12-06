# news5 R3 验证报告 — 槽位刷新（build+verify only）

- 比赛：`u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1`，2026-12-06 23:35 CST 截止，付费前 10 名。
- 现行 R2 条目：`01a2490e-78e5-73ad-af64-fea1103142da`（09:53 CST 提交，计入 16:18 CST 第 2 轮盲评，已用 2/6 次）。
- 本包：entry 3/6 候选，版次 05:35Z（槽位核实 2026-12-06 05:30–05:35Z 冻结）。**未提交、未推仓库、未打包**；提交流水线由巡查在 SHIP 后 15:45 CST 前执行。
- **判定：SHIP**（七项实质变动，六项 SHIP 门槛全过，证据见下）。

## 一、实质变动清单（新旧值 + 双源）

1. **Gambia 计票推进**：7.54% reporting / 18,409 counted（00:37Z）→ **18.87% reporting / 71,889 counted（03:00Z）**；Barrow 7,023/38.15% → **35,252/49.04%**，领先 Darboe 2,134 → **13,821 票**（Darboe 21,431/29.81%、Bensouda 10,824/15.06%、Gibba 2,455/3.41%）。双源：Wikipedia「2026 Gambian presidential election」结果表（Source: The Alkamba Times，crawl 2026-12-06 03:03 UTC）+ The Lonestar Post 2026-12-06（compiled from The Alkamba Times reporting of declared constituency results，03:00 GMT）。交叉验证：Gambiaj IEC 前四选区 7,023/38.1%（与 R2 旧值一致，证明推进链）；Seneweb 引 IEC 班珠尔三选区 Barrow 6,644/17,222=38.58%。局限：18.87% 表格同源于 Alkamba Times，图内标注「(Alkamba)」+「Banjul IEC: Barrow 38.6%. IEC declares tonight.」，不冒充 IEC 全国官方数。来源：https://en.wikipedia.org/wiki/2026_Gambian_presidential_election ；https://thelonestarpost.com/posts/2026-12-06-gambia-count-barrow-stretches-lead.html ；https://seneweb.com/en/news/Afrique/presidentielle-en-gambie-adama-barrow-arrive-en-tete-dans-les-trois-circonscriptions-de-banjul_n_999005650.html
2. **BTC 穿越 $44,000**：$43,576（Finnhub 01:31Z）→ **$44,023（Finnhub Binance BTC/USDT 2026-12-06 05:28:51Z，$44,023.49）**，+1.03% 且穿越整数关口。双源：Finnhub 05:28:51Z $44,023.49 + Darvas composite 04:44Z $44,101.11（Binance $44,141/Coinbase $44,088）+ Coinbase 04:57Z $44,079.62。另修正 R2 日期错误：$40,833 低点为**周六 13:09Z**（Binance，Cryptonews），非 R2 标的周日低点；市场条改标「Sat low $40,833 / 13:09Z Sat (Binance)」，Reuters 周六 13:05Z $41,399.77 保留。来源：https://finnhub.io/?q=%22BTC%22 ；https://darvas.app/crypto/prices/bitcoin ；https://cryptonews.com/exclusives/bitcoin-falls-40833-lowest-since-january-2024/
3. **Ukraine 新增 22 伤**：周六晚第三波制导炸弹袭击 Zaporizhzhia 住宅区，**22 人受伤含 4 名儿童**（截至 12-06 01:11 基辅时间）。双源：UA4.News 2026-12-06 00:16（引扎波罗热州军事管理局+国家警察，时间线 22:12 报 7 伤→01:11 报 22 伤）+ CGTN 2026-12-06 07:36 breaking。R2 因单源未采用，现入图。12 死口径不变：Reuters 周六稿「at least 12 killed overnight and on Saturday」（Moneycontrol 2026-12-05 20:32 IST 等同稿转载）+ NHK 2026-12-06；AP 窗口口径 10 双口径同框保留。分段条不变（Zaporizhzhia city 4 / Balabyne 2 / Kyiv+Kharkiv 4 / Rivne 1 / Izium 1 = 12，断言通过）。来源：https://www.moneycontrol.com/world/at-least-12-killed-in-russian-attacks-across-ukraine-kyiv-kaniv-dam-targeted-article-14096869.html ；https://ua4.news/en/news/2026/12/zaporizhzhia-evening-guided-bomb-attack-20-injured/ ；https://news.cgtn.com/news/2026-12-06/news-1SE0TjJVRBe/p.html
4. **Reko Diq 指控口径被推翻**：R2「India accused, no reply」→ **印度政府消息源周六驳斥为「usual baseless propaganda」**。双源：The Hindu 2026-12-05 23:17 IST + Outlook India 更新 2026-12-06 01:14（另 ANI 经 Times Now/Asianet）。8 名人质（1 澳大利亚+2 南非+5 巴基斯坦）+1 士兵阵亡+7 袭击者被击毙、Barrick 周六暂停运营、BLF 认领、Sharif 指印度代理——均成立（Reuters 经 Nikkei Asia 2026-12-06 07:46 JST、Al Jazeera 12-05、CNN 12-04/06）。图内 status 改「Barrick halted - India rejects claim」，detail 改「BLF claimed; Sharif blames India.」。来源：https://www.thehindu.com/news/international/india-slams-pakistan-over-indian-proxy-link-to-balochistan-attack/article71781927.ece ；https://www.outlookindia.com/amp/story/international/reko-diq-attack-nine-dead-pakistan-india-balochistan ；https://www.aljazeera.com/news/2026/12/5/armed-fighters-take-foreign-hostages-at-pakistans-barrick-copper-gold-mine
5. **Eisenkot 集团变动**：周六晚六名 B'Yachad 议员并入 Yashar，**Yashar 27 席与 Likud 持平**，Bennett 成 lone MK；有效集团 48→47。双源：Times of Israel 12-06 + Haaretz 2026-12-05（更新 12-06）+ Jerusalem Post 2026-12-05 23:42（更新 12-06 00:07）+ Ynet 12-05 23:41。授权周日午夜到期（Al Jazeera 2026-12-05 explainer）；Haaretz 称预计周日晚宣布组阁成功。截至 05:35Z 无宣布。图内只印双源证实的 27 席与午夜截止，status「expected to tell Herzog tonight」。来源：https://www.timesofisrael.com/all-six-members-of-bennetts-byachad-to-join-yashar-bringing-it-even-with-likud/ ；https://www.haaretz.com/israel-news/israel-politics/2026-12-05/ty-article/.premium/eisenkot-could-declare-government-by-sunday-source-says/000001a2-4779-dbe4-a3bb-677b988c0000 ；https://www.aljazeera.com/news/2026/12/5/december-6-deadline-looms-for-israels-government-where-do-things-stand
6. **南海周日新进展 + 天数修正**：**美国大使 Lee Lipton 周日声明强烈谴责** CCG 水炮与未经授权科研（美国驻菲使馆官网原文 + PNA/Inquirer/GMA 2026-12-06）；天数由 R2「Sunday day 10」修正为 **day 11**（Tan Suo Er Hao 11-26 进入菲 EEZ，周六第 10 天）。周六 CCG-4304 两次水炮 BRP Teresa Magbanua、11 次横切船头最近 110 米成立（PCG 声明经 Inquirer/GMA、Reuters 2026-12-05 17:25Z）。标题改「STANDOFF: DAY 11 SUNDAY」，chip 改 5-6 DEC。来源：https://ph.usembassy.gov/ambassador-lee-liptons-statement-on-the-harassment-by-china-coast-guard-unauthorized-maritime-scientific-research-in-philippine-eez-off-ilocos-norte/ ；https://www.reuters.com/world/china/china-says-it-used-water-cannon-against-philippine-vessel-south-china-sea-2026-12-05/
7. **乌克兰电力周日更新 + 删无源句**：**Ukrenergo 宣布周日 12-06 多数地区全天小时轮停**（LB.ua 2026-12-05 引 Ukrenergo）；13 地区受袭、周六晨 6 地区停电成立（能源部经 Ukrinform/Interfax-Ukraine）。标题改「SUNDAY: CUTS ACROSS UKRAINE」，chip 改 5-6 DEC；删除 R2 无源的「Moscow confirmed a 'massive strike'」。来源：https://www.ukrinform.net/rubric-economy/4191987-russian-strikes-cause-power-outages-in-six-regions-of-ukraine.html ；https://en.lb.ua/news/2026/12/05/53048_planned_power_cuts_run_around.html

附带修正（非独立变动项，随本版一并落地）：
- **F-16 口径更新**：CNN 周六引三名美国官员称正按潜在友军误击调查；Air & Space Forces Magazine 12-05 引知情人称初步审查倾向友军误击；空军参谋长 Wilsbach 称「premature to confirm」。正文改「US review leans friendly fire; Iran says US missile. Chief: premature.」，chip 改 4-5 DEC。来源：https://www.cnn.com/2026/12/04/politics/us-fighter-down-strait-of-hormuz-pilot-rescued?cid=external-feeds_iluminar_meta ；https://www.airandspaceforces.com/us-air-force-f-16-downed-near-iran-pilot-rescued-drone-boat/
- **霍尔木兹精度**：正文改「Flows 53% of prewar (Kpler)」（Kpler 截至 12-01 七日，战前 17.1M bpd 的 53%）；IRGC 触雷宣称无独立证实、CENTCOM 称主航道无雷均成立（Reuters 经 ISW/CTP 12-04）。
- **渣打目标价日期**：Kendrick 报告为**周五 12-04**（非 R2 审计写的周六），市场条小字改「StanChart Dec 4, from $100k」。来源：https://bitcoinmagazine.com/news/standard-chartered-bitcoin-forecast-60000 ；https://decrypt.co/384551/standard-chartered-halves-long-term-bitcoin-forecasts-over-ai-quantum-risks
- **WEEK AHEAD**：Fed 概率 91.3%（旧读数）→ **95.6% price +25bp（CME FedWatch，Dec 5）**（Motley Fool 2026-12-05 引 CME FedWatch：100% 加息、+25bp 95.6%）；R2 未核实的「Senate Saudi vote / USD/JPY 160.67」替换为已证实事项「Chess G11 Mon; Eisenkot Knesset vote within a week if announced.」。来源：http://www.fool.com/investing/2026/12/05/federal-reserve-a-december-rate-hike-looks-almost-certain-heres-how-im-investing-through-it/
- **F1 发车格确认**：Haas 因 Q2 不安全放车罚 €5,000，Bearman 保 P14、Verstappen 保 P4，无罚退（BoxBoxGP、PaddockNews24 12-06）；排位 Hadjar 杆位 1:23.956 等成立（Formula1.com 官方）。status 改「lights out 13:00Z - grid unchanged」。绝不预写结果。来源：https://www.formula1.com/en/latest/article/hadjar-storms-to-maiden-pole-position-in-abu-dhabi-from-antonelli-and-russell.srG9R9xWCP1eH8RNi216Q ；https://www.paddocknews24.com/en/news-f1/f1-abu-dhabi-unsafe-release-haas-fined-after-verstappen-incident/
- **报头计数**：「8 updated Sunday」→ **「9 updated Sunday」**，逐项：英雄（22 伤周日报道）、Gambia（03:00Z 计票）、Eisenkot（周六晚合并+今日截止）、F1（今日）、棋（今日）、沙滩足球（今日）、南海（美使馆周日谴责+day 11）、乌克兰电力（周日限电）、BTC（周日价）。

## 二、其余槽位复核（成立，未改或仅状态确认）

- **Chess G10**：周日 14:00Z Gukesh 执白，比分 Sindarov 5.5–3.5（9 局后），G9 周五 41 步和棋，先到 7.5 分夺冠、Sindarov 需 2.0 分（Chess.com、Times Now 12-06）。截稿时未开赛，保持赛前口径，只写已下着法（无）。来源：https://www.chess.com/news/view/2026-fide-world-chess-championship-game-10-1
- **沙滩足球**：决赛周日 18:30 GMT 于 Saly，塞内加尔 vs 摩洛哥；半决赛周五塞内加尔 4-1 安哥拉、摩洛哥 5-4 加时莫桑比克（CAF 官方 2026-12-05）。截稿后开球，只作预告。来源：https://www.cafonline.com/caf-beach-soccer-africa-cup-of-nations/news/senegal-and-morocco-set-for-thrilling-caf-beach-soccer-afcon-senegal-2026-final-on-sunday/
- **MI6**：Metreweli 周六多哈演讲俄军阵亡 >600,000、总伤亡 >1.6M、每月 50,000 死伤，比 9 月估计高约 100,000（AP 经 Times of Israel、CNN 2026-12-05）。chip 5 DEC 保留。
- **福建隧道**：周五 23:50 Jikeng 隧道货车轮胎起火，26 死 10 伤，**58 辆车被困**、05:25 周六灭火、5 人被拘（CCTV/Xinhua 经 Al Jazeera、CNA 2026-12-05、CGTN 2026-12-06、China Daily HK）。原文全保留。来源：https://english.news.cn/20261205/ddb82c68062a4b21b5f62ab1e44cacf3/c.html
- **真主党**：Qassem 周六称政治攻势+号召抗议（Reuters 2026-12-05），周日无新进展，原文保留。
- **厄尔尼诺**：WMO 2026-12-03 更新，1950 年以来最强、近 100% 概率持续至 2027 年 3 月（WMO 经 Scimex、Business Standard）。3 DEC BG 保留。
- **Brent**：$91.63 周五收盘 -1.41%（Bloomberg 经 Rigzone），周末无新价，保留。

## 三、日期审计（17/17）

| # | 故事 | 图内日期标注 | 双源核对 |
|---|---|---|---|
| 1 | Ukraine 英雄（12 死+22 伤） | SUN UPDATE / 5-6 DEC | Reuters 周六稿 12 死 + UA4.News/CGTN 周六晚 22 伤周日报道 ✓ |
| 2 | Gambia 计票 | 6 DEC / LIVE 18.87% 03:00Z | Alkamba 表 03:00 GMT + Lonestar Post 12-06；IEC 班珠尔交叉 ✓ |
| 3 | Eisenkot 截止 | 6 DEC / TODAY | 合并周六晚（ToI/Haaretz/JPost）+ 授权周日午夜到期（Al Jazeera）✓ |
| 4 | F1 决赛 | 6 DEC / 13:00Z | Formula1.com 排位 + 周日 17:00 当地正赛；发车格不变 ✓ |
| 5 | Chess G10 | 6 DEC / 14:00Z | Chess.com G10 预告周日 15:00 CET=14:00Z ✓ |
| 6 | 沙滩足球决赛 | 6 DEC / 18:30Z | CAF 官方 12-05 确认周日 18:30 GMT ✓ |
| 7 | Reko Diq | 5 DEC | 袭击 12-04/05（CNN/Al Jazeera）+ 印度驳斥周六（Hindu/Outlook）✓ |
| 8 | MI6 估计 | 5 DEC | 多哈演讲周六 12-05（AP/CNN），周日报道 ✓ |
| 9 | 福建隧道 | 4-5 DEC | 周五 23:50 起火、周六 05:25 灭火（Xinhua/CNA）✓ |
| 10 | BTC 价格 | 6 DEC / 05:28Z Sun | Finnhub 05:28:51Z + Darvas 04:44Z ✓ |
| 11 | 渣打目标价 | Dec 4（市场条） | Kendrick 周五 12-04 报告（Bitcoin Magazine/Decrypt）✓ |
| 12 | 南海对峙 | 5-6 DEC / day 11 | 水炮周六（PCG/Reuters）+ 美使馆周日谴责（使馆官网）；11-26 进入→周日第 11 天 ✓ |
| 13 | 霍尔木兹 | 4 DEC | IRGC 宣称 12-01–04 + CENTCOM 12-04 经 ISW/CTP ✓ |
| 14 | F-16 | 4-5 DEC | 12-04 弹射（CENTCOM）+ 周六调查口径（CNN/ASF Mag）✓ |
| 15 | 乌克兰电力 | 5-6 DEC | 周六 6 地区停电（能源部）+ 周日全天限电（Ukrenergo）✓ |
| 16 | 真主党 | 5 DEC | Qassem 周六声明（Reuters 12-05）✓ |
| 17 | 厄尔尼诺 | 3 DEC BG | WMO 2026-12-03 更新 ✓ |

WEEK AHEAD（不计故事数）：Fed 决议周三 12-09，95.6% +25bp（CME FedWatch，Dec 5）✓；棋 G11 周一 ✓。

## 四、验证证据（第 16 条：跑在最终成品文件上）

- 最终文件：`entry.png` 682,693 字节，sha256 `1389d2ba62646d8ccfbda1ef5b887350de076c6931aee55fc1df6779149cd082`；`render.py` sha256 `2cf9ea3d665c9fbff41b039ee0755f7c91a625c115f573ed3d0ab00863bd86ea`；`main.ts` sha256 `c8cb54dd0681801749c4c94874596607bd6430d59ef4ee424066c68a1999e0b9`（pin 对齐 entry.png）。entry.png 1024×1024 RGB 真 PNG。
- render x3（README 定稿后对最终成品重跑）：5.82s / 4.61s / 4.37s，三次 sha256 全同 `1389d2ba…`，字节一致。渲染断言全过（标题 ≤2 行、正文 ≤3 行、status 溢出、故事数 1+5+3+6+2==17、toll 分段求和 12、Gambia 四人合计 69,962）。
- sandbox x2：只读副本（bot 文件 0444/目录 0555、输出 0777）、cwd=/、taskset -c 0 单核、uid/gid 65534、PATH 无 ffmpeg、MAKEFUN_BOT_DIR/MAKEFUN_OUTPUT_DIR 按站方口径跑 `node main.ts`（Node v24.22.1）：0.71s / 0.90s，落地文件与源 entry.png 字节一致（682,693 字节）。
- 最慢单次运行 **5.82s**（最终重跑 render 第 1 次），占 60s 预算 9.7%，远低于 30s 安全边际（50%）。
- 5 秒测试：目检成品图，英雄头条「12 DEAD AS RUSSIA TARGETS THE DAM」、SUNDAY DECIDES 裁决栏（TONIGHT/13:00Z/14:00Z/18:30Z 芯片）、Gambia 条形图（Barrow 49.0%）一眼可辨，与 R2 同级可读，无溢出/重叠。
- 作者身份：`render.py` 与 `main.ts` 由本会话用 write 工具整体重写（版式参数照 R2 冻结值）；assets 8 个 Noto 字体为二进制复制。README.md 保留三个 live 徽章+比赛链接。
- 建议标题（152 字符 ≤200）：`Sunday 6 December 2026: 17 dated, sourced stories — Gambia 18.87% counted, Barrow 49.0%; Ukraine 12 dead, 22 hurt; BTC tops $44,000; five verdicts today`

## 五、决赛版（entry 4/6）翻槽提示（供巡查 23:00 CST 前执行）

- F1：今晚约 21:00–22:45 CST 完赛，翻槽须双源 RESULT/LIVE（官方成绩+F1.com），绝不单源预写。
- 棋 G10：只写已下着法与实际比分（14:00Z 开赛，截稿前可能未结束，LIVE 口径）。
- Gambia：IEC 周日晚宣告，宣告后以 IEC 官方数替换 Alkamba 汇总并标注。
- Eisenkot：周日晚若宣布组阁，status 翻 RESULT 并写明 Knesset 信任投票一周内；未宣布则写明授权到期状态。
- 沙滩足球 18:30Z 开球，决赛版截稿前若已结束须双源比分再翻。
