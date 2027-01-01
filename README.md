<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/chat-dark.svg" />
    <img src="assets/chat-light.svg" width="100%" alt="嗨，我是 YZC0219，数据科学与大数据技术专业学生。我在做能迹 EnergyTrace，想弄清一个车间的能耗为什么涨了近三成。" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/typing-dark.svg" />
    <img src="assets/typing-light.svg" width="100%" alt="I study data science and build EnergyTrace. Energy use rose 29.44%. How much did output change?" />
  </picture>
</p>

<p align="center">
  <a href="https://github.com/YZC0219/industrial_energy_analysis"><strong>能迹 EnergyTrace</strong></a> ·
  <a href="https://yzc0219.github.io/industrial_energy_analysis/"><strong>看在线报告 ↗</strong></a> ·
  <a href="https://github.com/YZC0219?tab=repositories">All projects</a>
</p>

<p align="center">
  <a href="https://github.com/YZC0219?tab=followers"><img src="https://img.shields.io/github/followers/YZC0219?label=Followers&amp;style=flat-square&amp;color=087e72" alt="GitHub followers" /></a>
  <a href="https://github.com/YZC0219?tab=repositories"><img src="https://img.shields.io/github/stars/YZC0219?label=Stars&amp;style=flat-square&amp;color=5b78aa" alt="GitHub stars" /></a>
  <a href="https://github.com/YZC0219/YZC0219/actions/workflows/refresh-profile.yml"><img src="https://github.com/YZC0219/YZC0219/actions/workflows/refresh-profile.yml/badge.svg" alt="Daily profile refresh" /></a>
</p>

## 你好，我是 YZC0219

我读的是数据科学与大数据技术，最近在做一个跟工厂用能有关的项目，叫 **能迹**。

有一次，新数据明明已经入库，报表上的数字却没变。我顺着查询往回找，才发现日期表还停在旧的日期。两张表一关联，新数据就被筛掉了。现在我喜欢挑一条记录，从原始文件一路追到报表，看看它最后算到了哪儿。

我平时用 AI 帮忙写代码、找思路。最有意思的部分，往往是跑出来的结果跟我想的不一样，得一步步往回查。

I'm YZC0219, a data science student building **EnergyTrace**. I once tracked a batch of missing readings down to a calendar table that ended too soon. Now I like to follow a reading all the way from the raw file to the chart. I use AI to help me code and test my ideas against the data.

## 项目 · Projects

<a href="https://github.com/YZC0219/industrial_energy_analysis"><img src="assets/energytrace.svg" width="100%" alt="能迹 EnergyTrace——工业能源智能决策平台。模拟工厂表面处理车间的月能耗从 142.376 tce 增至 184.296 tce。" /></a>

### [能迹 EnergyTrace——工业能源智能决策平台](https://github.com/YZC0219/industrial_energy_analysis)

最早，我想把一家模拟工厂两年的用能记录整理成一份可以筛选的报告。后来，我在报告里看到一条预警。**表面处理车间的能耗比上个月高了 29.44%，到底多用在哪儿了？**

我翻了生产记录。10 月有 8 天没开工，11 月每天都在生产。按 10 月的水平算，光是多做的那部分就要多用 29.51 吨标准煤。实际多用了 41.92 吨。两者相差的 12.41 吨，来自每平方米能耗的上升。

我把这段排查过程做进了决策工作台。点开预警就能对照产量和单耗，往下还能看未来 7 天的用能预测、换个生产时段算电费，或者记下整改措施，过一段时间再看结果。

**EnergyTrace** started as a report for a simulated factory. When one workshop's energy use rose 29.44%, I wanted to see how much came from higher output. The workbench now lets you follow that question from a monthly alert to a cost comparison and a follow-up review.

[看在线报告 ↗](https://yzc0219.github.io/industrial_energy_analysis/) · [试用工作台](https://github.com/YZC0219/industrial_energy_analysis/blob/main/README.md#本地试用) · [读代码](https://github.com/YZC0219/industrial_energy_analysis/pull/1) · [English walkthrough](https://github.com/YZC0219/industrial_energy_analysis/blob/main/README.en.md)

### 其他作品 · Other projects

<p>
  <a href="https://github.com/YZC0219/production-operations-dashboard"><img src="assets/operations.svg" width="49%" alt="生产运营看板：设备、排产、质量与库存；Flask、SQLite、ECharts、Excel" /></a>
  <a href="https://github.com/YZC0219/annual-influenza-dashboard"><img src="assets/influenza.svg" width="49%" alt="年度流感监测大屏：年份、地区、年龄组联动筛选；模拟数据展示" /></a>
</p>

- [**生产运营看板**](https://github.com/YZC0219/production-operations-dashboard)　把排产、设备、质检和库存放进同一个看板，导入 Excel 时先检查数据。<br>
  *Production dashboard for schedules, equipment, quality checks and inventory.*
- [**年度流感监测大屏**](https://github.com/YZC0219/annual-influenza-dashboard)　用模拟数据做联动筛选，选定地区和年龄段后，就能对比不同月份的变化。<br>
  *Explore simulated flu trends by month, region and age group.*

## 工具和实验 · Toolbox

做能迹时，我用 Python 清洗数据，在 MySQL 里写 SQL 做汇总，FastAPI 把查询结果送到页面。为了查出改动影响了哪些数字，项目里留了 29 组 SQL 的查询结果，可以逐项对照。页面上的筛选和操作则用 Playwright 来测。

我还拿 [1.057 GB 的公开电力数据](https://github.com/YZC0219/industrial_energy_analysis/tree/main/bigdata_benchmark)做过一次单机实验。PySpark 用 56.78 秒跑完清洗和汇总。其中一份 850.7 MB 的电表文件转成 Parquet 后只剩 100.89 MB。

*I use Python, MySQL and FastAPI to build the app, then check the results with SQL snapshots and browser tests. In a separate PySpark experiment, I processed 1.057 GB of public electricity data in 56.78 seconds on one machine.*

<details>
<summary>展开学习路线和工具清单 · Tools I use</summary>

<img src="assets/learning-map.svg" width="100%" alt="从数据清洗、数仓建模到预测、报告和交互界面。" />

<!-- TOOLBOX:START -->
### 数据分析与建模

<table align="center">
  <tr>
    <td align="center" width="140"><img src="https://techstack-generator.vercel.app/python-icon.svg" width="48" height="48" alt="Python" /><br /><sub>Python</sub></td>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/pandas/pandas-original.svg" width="48" height="48" alt="pandas" /><br /><sub>pandas</sub></td>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/numpy/numpy-original.svg" width="48" height="48" alt="NumPy" /><br /><sub>NumPy</sub></td>
    <td align="center" width="140"><img src="assets/icons/scipy.svg" width="48" height="48" alt="SciPy" /><br /><sub>SciPy</sub></td>
  </tr>
  <tr>
    <td align="center" width="140"><img src="https://techstack-generator.vercel.app/mysql-icon.svg" width="48" height="48" alt="MySQL" /><br /><sub>MySQL</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=sqlite" width="48" height="48" alt="SQLite" /><br /><sub>SQLite</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=sklearn" width="48" height="48" alt="Scikit-learn" /><br /><sub>Scikit-learn</sub></td>
    <td align="center" width="140"><img src="assets/icons/lightgbm.svg" width="48" height="48" alt="LightGBM" /><br /><sub>LightGBM</sub></td>
  </tr>
  <tr>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=pytorch" width="48" height="48" alt="PyTorch" /><br /><sub>PyTorch</sub></td>
    <td align="center" width="140"><img src="assets/icons/shap.svg" width="48" height="48" alt="SHAP" /><br /><sub>SHAP</sub></td>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/matplotlib/matplotlib-original.svg" width="48" height="48" alt="Matplotlib" /><br /><sub>Matplotlib</sub></td>
    <td align="center" width="140"><img src="assets/icons/apacheecharts.svg" width="48" height="48" alt="ECharts" /><br /><sub>ECharts</sub></td>
  </tr>
</table>

PyTorch 与深度模型按可选依赖启用；ECharts 用于生产运营看板。

### 数仓与实时处理

<table align="center">
  <tr>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/hadoop/hadoop-original.svg" width="48" height="48" alt="Hadoop" /><br /><sub>Hadoop</sub></td>
    <td align="center" width="140"><img src="assets/icons/apachehive.svg" width="48" height="48" alt="Hive" /><br /><sub>Hive</sub></td>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/apachespark/apachespark-original.svg" width="48" height="48" alt="Spark" /><br /><sub>Spark</sub></td>
    <td align="center" width="140"><img src="assets/icons/datax.svg" width="48" height="48" alt="DataX" /><br /><sub>DataX</sub></td>
  </tr>
  <tr>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/apacheairflow/apacheairflow-original.svg" width="48" height="48" alt="Airflow" /><br /><sub>Airflow</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=kafka" width="48" height="48" alt="Kafka" /><br /><sub>Kafka</sub></td>
    <td align="center" width="140"><img src="assets/icons/apacheflink.svg" width="48" height="48" alt="Flink" /><br /><sub>Flink</sub></td>
    <td align="center" width="140"><img src="assets/icons/iceberg.svg" width="48" height="48" alt="Iceberg" /><br /><sub>Iceberg</sub></td>
  </tr>
  <tr>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/clickhouse/clickhouse-original.svg" width="48" height="48" alt="ClickHouse" /><br /><sub>ClickHouse</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=redis" width="48" height="48" alt="Redis" /><br /><sub>Redis</sub></td>
    <td align="center" width="140"><img src="assets/icons/metabase.svg" width="48" height="48" alt="Metabase" /><br /><sub>Metabase</sub></td>
    <td align="center" width="140"><img src="assets/icons/great-expectations.svg" width="48" height="48" alt="Great Expectations" /><br /><sub>Great<br />Expectations</sub></td>
  </tr>
</table>

分层数仓、实时处理与湖仓扩展的单节点 / 本机实验；运行方式和验证范围见主项目文档。

### 服务、前端与工程工具

<table align="center">
  <tr>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=fastapi" width="48" height="48" alt="FastAPI" /><br /><sub>FastAPI</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=flask" width="48" height="48" alt="Flask" /><br /><sub>Flask</sub></td>
    <td align="center" width="140"><img src="assets/icons/uvicorn.svg" width="48" height="48" alt="Uvicorn" /><br /><sub>Uvicorn</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=postgres" width="48" height="48" alt="PostgreSQL" /><br /><sub>PostgreSQL</sub></td>
  </tr>
  <tr>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=html" width="48" height="48" alt="HTML" /><br /><sub>HTML</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=css" width="48" height="48" alt="CSS" /><br /><sub>CSS</sub></td>
    <td align="center" width="140"><img src="https://techstack-generator.vercel.app/js-icon.svg" width="48" height="48" alt="JavaScript" /><br /><sub>JavaScript</sub></td>
    <td align="center" width="140"><img src="assets/icons/openpyxl.svg" width="48" height="48" alt="openpyxl" /><br /><sub>openpyxl</sub></td>
  </tr>
  <tr>
    <td align="center" width="140"><img src="https://techstack-generator.vercel.app/docker-icon.svg" width="48" height="48" alt="Docker" /><br /><sub>Docker</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=linux" width="48" height="48" alt="Linux" /><br /><sub>Linux</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=powershell" width="48" height="48" alt="PowerShell" /><br /><sub>PowerShell</sub></td>
    <td align="center" width="140"><img src="https://skillicons.dev/icons?i=git" width="48" height="48" alt="Git" /><br /><sub>Git</sub></td>
  </tr>
  <tr>
    <td align="center" width="140"><img src="https://techstack-generator.vercel.app/github-icon.svg" width="48" height="48" alt="GitHub" /><br /><sub>GitHub</sub></td>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/githubactions/githubactions-original.svg" width="48" height="48" alt="GitHub Actions" /><br /><sub>GitHub<br />Actions</sub></td>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/pytest/pytest-original.svg" width="48" height="48" alt="pytest" /><br /><sub>pytest</sub></td>
    <td align="center" width="140"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/playwright/playwright-original.svg" width="48" height="48" alt="Playwright" /><br /><sub>Playwright</sub></td>
  </tr>
</table>

PostgreSQL 用于 Airflow 元数据库；openpyxl 支持看板 Excel 导入；pytest / Playwright 用于回归与浏览器验收。

<p align="center"><sub>图标表示项目涉及的技术与工具，不代表熟练度评级；部分扩展需要独立环境或可选依赖。</sub></p>
<!-- TOOLBOX:END -->

</details>

## 项目笔记 · Field notes

**清洗后反而多了预警。** 一行里只有一个读数异常，我却删掉了整行，连正常的数据也一起丢了。按车间和日期统计，有 34 组记录少了一种能源。我改成只补有问题的读数，重新跑了一遍，这个数字就降到了 0。

**电费能降，用电量却没变。** 我把一部分生产挪到电价低的时段。按示例算，一天能少花 860 元，用电量却一度都没少。现在再看节能方案，我会分别问两句。少花了多少钱？少用了多少能源？

*Two lessons stuck with me. Dropping a whole row can erase good readings along with a bad one. Moving a shift can also lower the bill without saving a single kilowatt-hour.*

[排查笔记](https://github.com/YZC0219/industrial_energy_analysis/blob/main/docs/问题发现与工程复盘.md) · [学习计划](https://github.com/YZC0219/industrial_energy_analysis/blob/main/docs/两个月项目学习计划.md)

## 近期动态 · Activity

<img src="assets/activity.svg" width="100%" alt="过去一年 GitHub 贡献热力图、近 30 日活跃天数、公开仓库与 Stars；每日自动刷新" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snake-dark.svg" />
  <img src="assets/snake-light.svg" width="100%" alt="贪吃蛇沿着我的真实 GitHub 贡献格子移动；由每日工作流重新生成。" />
</picture>

<img src="assets/recent-projects.svg" width="100%" alt="三个代表项目的最近推送日期与最新提交主题；每日自动刷新" />

<details>
<summary>查看最新提交与统计说明</summary>

<!-- ACTIVITY:START -->
最近刷新：**2027-01-01 · Asia/Shanghai**。贡献日历与作品更新每天自动同步。

- [EnergyTrace · 能迹](https://github.com/YZC0219/industrial_energy_analysis) · 2027-01-01 · [feat(studio): React Studio 企业闭环联动、6 页签浏览器验收、全栈 CI 与双语文档同步 / Wire enterprise closed-loop in React Studio with 6-tab Playwright E2E, CI coverage, and bilingual docs](https://github.com/YZC0219/industrial_energy_analysis/commit/50a7c4265b39cff5f661ab21145780778cbbf183)
- [流感监测大屏](https://github.com/YZC0219/annual-influenza-dashboard) · 2026-11-16 · [为在线演示补上圆形图谱和可拖动月份印章。](https://github.com/YZC0219/annual-influenza-dashboard/commit/8cd3709ece4106f9dc7bf6935a2d4a4ea862f4b5)
- [生产运营看板](https://github.com/YZC0219/production-operations-dashboard) · 2026-09-22 · [feat: add device configuration alarms OEE backups and Windows service](https://github.com/YZC0219/production-operations-dashboard/commit/fc717abab31017fb149fc3b3b399c8e37e263734)
<!-- ACTIVITY:END -->

贡献热力图来自 GitHub 原生贡献日历，覆盖过去一年；贡献并不等同于提交次数。仓库统计覆盖公开、非 Fork 仓库，语言按仓库主要语言计数。作品卡片展示精选项目的推送日期与最新提交主题。

页面每日通过 GitHub Actions 刷新，也支持手动触发。能迹卡片展示的是模拟车间的月度数据。贡献图和贪吃蛇使用我的 GitHub 贡献记录。[查看刷新记录](https://github.com/YZC0219/YZC0219/actions/workflows/refresh-profile.yml) · [查看生成脚本](scripts/update_profile.py)

</details>

<details>
<summary>查看数据实验室动画与组件来源</summary>

<img src="assets/intro.gif" width="100%" alt="原创三幕数据实验室动画：构建、核验、解释" />

聊天气泡与打字：[生成源码](scripts/create_social_assets.py)。实验室动画：[生成源码](scripts/create_intro.py)。贡献贪吃蛇：[Platane/snk](https://github.com/Platane/snk)。技术图标：[TechStack Generator](https://techstack-generator.vercel.app/)、[Skill Icons](https://github.com/tandpfun/skill-icons)、[Devicon](https://github.com/devicons/devicon) 与 [Simple Icons](https://github.com/simple-icons/simple-icons)。少数工具使用原创缩写标识；来源见[图标说明](assets/icons/NOTICE.md)。

</details>
