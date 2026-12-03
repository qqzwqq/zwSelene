# 我是挖洋镐的

<div align="center">
  <img src="logo.jpg" alt="我是挖洋镐的 Logo" width="120">
</div>

> 🎬 **我是挖洋镐的** 是以 [MoonTV](https://github.com/MoonTechLab/LunaTV) v100 版本 / [Helios](https://github.com/MoonTechLab/Helios) 为后端的客户端，保证原汁原味的同时，优化了移动端和桌面端操作体验。它基于 **Flutter** 构建，目前支持 Android、iOS、macOS 和 Windows 平台。

<div align="center">

![Flutter](https://img.shields.io/badge/Flutter-3.4.3+-02569B?logo=flutter)
![Dart](https://img.shields.io/badge/Dart-3.4.3+-0175C2?logo=dart)
![Android](https://img.shields.io/badge/Android-5.0+(API_21)-3DDC84?logo=android)
![iOS](https://img.shields.io/badge/iOS-13.0+-000000?logo=ios)
![macOS](https://img.shields.io/badge/macOS-11.0+-000000?logo=apple)
![Windows](https://img.shields.io/badge/Windows-10+-0078D6?logo=windows)

</div>

<details>
  <summary>点击查看移动端截图</summary>
  <img src="screenshot/Screenshot_1.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_2.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_3.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_4.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_5.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_6.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_8.png" alt="项目截图" width=300>
  <img src="screenshot/Screenshot_7.png" alt="项目截图">
</details>

<details>
  <summary>点击查看 pc 端 / 宽屏设备截图</summary>
  <img src="screenshot/Screenshot_9.png" alt="项目截图">
  <img src="screenshot/Screenshot_10.png" alt="项目截图">
  <img src="screenshot/Screenshot_11.png" alt="项目截图">
  <img src="screenshot/Screenshot_12.png" alt="项目截图">
  <img src="screenshot/Screenshot_13.png" alt="项目截图">
  <img src="screenshot/Screenshot_14.png" alt="项目截图">
</details>

项目源码见 https://github.com/qqzwqq/zwSelene-Source

### 请不要在 B站、小红书、微信公众号、抖音、今日头条或其他中国大陆社交平台发布视频或文章宣传本项目，不授权任何“科技周刊/月刊”类项目或站点收录本项目。

---

## 📚 快速导航

- [📡 LunaTV / MoonTV 订阅中心](#-lunatv--moontv-订阅中心)
- [📊 API 健康报告](#-api-健康报告每日自动检测)
- [🔄 自动更新与检测](#-自动更新与检测)
- [✨ 客户端功能特性](#-功能特性)
- [📱 支持平台](#-支持平台)
- [📖 使用说明](#-使用说明)
- [⚠️ 免责声明](#️-免责声明)

---

---

## 📡 LunaTV / MoonTV 订阅中心

本分支持续聚合多个公开社区配置仓库，生成可直接查看、复制的订阅文件。当前版本共 **115 个去重 API 源**，其中 **71 个普通分类、44 个由上游明确标注的 18+ 分类**。每次更新都会重新抓取上游配置并按 API 地址去重。

> **快速开始：** 如果客户端支持 LunaTV / MoonTV 的 Base58 订阅格式，优先复制下方「完整 Base58 订阅」。如果需要检查配置内容，请打开 JSON 文件。

### 🚀 一键订阅

| 类型 | 用途 | 订阅链接 |
|---|---|---|
| ⭐ **完整 Base58 订阅（推荐）** | 适用于支持 LunaTV Base58 配置的客户端 | [打开 / 复制 merged.txt](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/merged.txt) |
| **完整 JSON 配置** | 查看或导入原始 `api_site` 配置 | [打开 merged.json](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/merged.json) |
| **聚合源状态报告** | 查看上游抓取结果、去重数量和分类统计 | [查看 health-report.json](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/health-report.json) |
| **API 每日健康报告** | 查看每个 API 的状态、搜索检测、成功率和 7 天趋势 | [查看 api-health-report.md](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/api-health-report.md) |
| **API 健康报告 JSON** | 供程序读取检测数据 | [查看 api-health-report.json](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/api-health-report.json) |

**Base58 订阅地址（可直接复制）：**

```text
https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/merged.txt
```

**JSON 配置地址：**

```text
https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/merged.json
```

### 📦 当前源数量

| 分类 | 数量 | 说明 |
|---|---:|---|
| 🎬 普通分类 | **71** | 上游未明确标记为成人内容的 API |
| 🔞 18+ 分类 | **44** | 仅统计上游名称中明确标记成人 / 18+ 的 API |
| **合计** | **115** | 按规范化 API 地址去重后的当前数量 |

<details>
<summary>🔍 查看聚合来源与处理规则</summary>

当前配置聚合自多个社区公开仓库，包括：

- [hafrey1/LunaTV-config](https://github.com/hafrey1/LunaTV-config)
- [harrywang1912/lunatv-config](https://github.com/harrywang1912/lunatv-config)
- [twfans/lunatv-config](https://github.com/twfans/lunatv-config)
- [vodtv/api](https://github.com/vodtv/api)
- [DaLongZhuaZi/moontv-config](https://github.com/DaLongZhuaZi/moontv-config)
- [shijianus/moontv-source](https://github.com/shijianus/moontv-source)

聚合处理规则：

1. 尽可能保留上游完整配置，不因普通 / 18+ 分类而主动删减。
2. 对 API 地址进行规范化，识别并拆除部分 `?url=` 代理包装，减少同一接口重复计数。
3. 过滤明显不属于影视采集接口的普通网页地址。
4. 上游配置抓取失败时记录错误，不把未抓取成功的配置伪装成有效结果。
5. 新增源会进入健康检测；HTTP / JSON 正常不代表搜索、详情或播放一定可用。

</details>

<details>
<summary>📖 如何使用订阅</summary>

1. 复制上方完整 Base58 订阅地址。
2. 打开支持 LunaTV / MoonTV 配置格式的客户端。
3. 在远程订阅、配置导入或数据源设置中粘贴地址。
4. 保存并刷新配置；如果客户端只接受 JSON，请使用上方 `merged.json` 地址。

不同客户端的导入入口和格式支持可能不同，请以客户端自身说明为准。不要把 Base58 文本当作普通 JSON 文件导入。

</details>

---

## 📊 API 健康报告（每日自动检测）

健康检测会逐个检查聚合列表中的 API，并分别测试列表接口与搜索请求。报告采用参考项目的明细表格式，展示官网 / API 地址、搜索功能、最近 30 天累计成功与失败次数、成功率，以及最近 7 天每日趋势。新加入的 API 从首次检测开始累计。**最近一次已生成报告**显示：

| 检测项目 | 数量 |
|---|---:|
| 纳入检测的 API | **115** |
| 返回正常 JSON | **91** |
| 异常或待验证 | **24** |

- [📄 在线查看完整检测明细](https://github.com/qqzwqq/zwSelene/blob/luna-source-aggregate/dist/api-health-report.md)
- [📦 下载 JSON 检测数据](https://raw.githubusercontent.com/qqzwqq/zwSelene/luna-source-aggregate/dist/api-health-report.json)

> 检测结果会每日更新。成功率按最近 30 天的检测记录累计；7 天趋势中「➖」表示当天没有检测。「无搜索结果」表示搜索请求没有返回条目，不等同于接口故障。列表接口和搜索请求正常，也不代表详情数据完整或视频能够播放。

## 🔄 自动更新与检测

| 任务 | 频率 / 触发方式 | 工作流 |
|---|---|---|
| 配置源聚合 | 每 6 小时自动运行，也可手动触发 | [订阅聚合工作流](https://github.com/qqzwqq/zwSelene/actions/workflows/update-luna-sources.yml) |
| API 健康检测 | 每日自动运行，也可手动触发 | [每日健康检测工作流](https://github.com/qqzwqq/zwSelene/actions/workflows/daily-api-health.yml) |

<details>
<summary>🛠️ 手动更新 / 查看运行记录</summary>

- [运行订阅聚合](https://github.com/qqzwqq/zwSelene/actions/workflows/update-luna-sources.yml)：打开工作流，点击 **Run workflow**。
- [运行 API 健康检测](https://github.com/qqzwqq/zwSelene/actions/workflows/daily-api-health.yml)：打开工作流，点击 **Run workflow**。
- 如果订阅文件暂时没有更新，请先查看对应 Actions 最近一次运行是否成功。

</details>

### ⚠️ 使用提醒

- 配置源来自第三方社区，项目不控制上游服务的稳定性，也不保证所有源长期可用。
- API 可访问不等于内容可播放或获得版权授权，请遵守所在地法律法规及上游项目规则。
- 上游明确标注的 18+ 分类仅限成年人；请勿向未成年人展示或提供访问。
- 本项目仅聚合公开配置数据，不托管、不存储、不提供音视频文件或媒体流。

---

## ✨ 功能特性

### 🎯 核心功能
- **多源聚合搜索** - 支持多个视频源的聚合搜索，快速找到想看的内容
- **智能播放记录** - 自动记录播放进度，支持断点续播
- **个人收藏夹** - 收藏喜欢的影视作品，方便随时观看
- **多平台支持** - 支持电影、电视剧、动漫、综艺等多种内容类型
- **DLNA 投屏** - 大屏看片就是爽

### 🎨 用户体验
- **现代化 UI** - 基于 Material Design 3 的现代化界面设计
- **深色模式** - 支持深色/浅色主题切换，护眼更舒适
- **流畅动画** - 丰富的交互动画，提升使用体验

### 🔧 技术特性
- **高性能播放** - 移动端使用 Awesome Video Player + FVP 后端，桌面端使用 Media Kit，支持多种视频格式
- **智能缓存** - 图片缓存和数据缓存机制，提升加载速度
- **网络优化** - 支持 WebSocket 实时通信，响应更迅速
- **跨平台适配** - 针对不同平台优化的播放器和 UI 控件

## 📱 支持平台

- **Android** - 最低支持 Android 5.0 (API 21)
- **iOS** - 最低支持 iOS 13.0
- **macOS** - 最低支持 macOS 11.0 (Big Sur)
- **Windows** - 最低支持 Windows 10

## 📖 使用说明

### 首次使用
1. 启动应用后，系统会自动检查登录状态
2. 如未登录，会跳转到登录页面
3. 登录成功后进入主界面

### 主要功能
- **首页** - 查看热门内容、继续观看、个人收藏
- **搜索** - 多源聚合搜索，支持实时搜索建议
- **分类浏览** - 按电影、电视剧、动漫、综艺分类浏览
- **播放器** - 支持多种播放控制，自动记录播放进度

## 🏗️ 技术架构

### 核心技术栈
- **Flutter 3.4.3** - 跨平台 UI 框架
- **Dart 3.4.3** - 编程语言
- **Provider** - 状态管理
- **Dio** - HTTP 网络请求
- **FVP** - 播放器后端
- **Awesome Video Player** - 移动端播放器前端
- **Media Kit** - 桌面端播放器前端
- **Cached Network Image** - 图片缓存
- **DLNA Dart** - 投屏功能

## ⚠️ 免责声明

**重要提醒：**

1. **仅供学习交流** - 本项目仅用于技术学习和交流目的，不提供任何商业服务。

2. **内容来源** - 本应用聚合的内容来源于第三方平台，我们不对内容的合法性、准确性、完整性或可用性承担任何责任。

3. **版权声明** - 所有影视内容的版权归原作者和版权方所有，请用户自觉遵守相关法律法规，支持正版。

4. **使用风险** - 用户使用本应用所产生的任何直接或间接损失，开发者不承担任何责任。

5. **合规使用** - 请用户在使用过程中遵守当地法律法规，不得用于任何违法用途。

6. **数据安全** - 虽然我们重视用户隐私，但请用户自行承担数据安全风险。

**使用本应用即表示您已阅读并同意上述免责声明。**

## 🙏 致谢

- [MoonTV](https://github.com/MoonTechLab/LunaTV) - 后端服务支持
- [Flutter](https://flutter.dev/) - 跨平台开发框架
- 所有用户的支持
---

<div align="center">
  <p>如果这个项目对您有帮助，请给个 ⭐️ 支持一下！</p>
</div>

[![Star History Chart](https://api.star-history.com/svg?repos=MoonTechLab/Selene&type=Date)](https://www.star-history.com/#MoonTechLab/Selene&Date)
